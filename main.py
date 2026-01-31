from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.responses import JSONResponse
import uuid
from jose import jwt, JWTError
from app.core.config import settings
from app.core.telemetry import TelemetryEvent, DecisionOutcome
from app.core.security import replay_guard
from app.integration.bucket import bucket_sink

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)
security = HTTPBearer()

async def log_decision(
    request: Request, 
    outcome: DecisionOutcome, 
    reason: str = None, 
    subject: str = "anonymous",
    metadata: dict = {}
):
    event = TelemetryEvent(
        event_id=str(uuid.uuid4()),
        request_id=request.state.request_id if hasattr(request.state, "request_id") else str(uuid.uuid4()),
        outcome=outcome,
        reason=reason,
        subject=subject,
        resource=str(request.url.path),
        client_ip=request.client.host,
        metadata=metadata
    )
    try:
        await bucket_sink.emit(event)
    except Exception as e:
        print(f"Telemetry Emission Failed: {e}")
    return event

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request.state.request_id = str(uuid.uuid4())
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.state.request_id
    return response

@app.get("/health")
async def health_check():
    return {"status": "operational", "version": settings.VERSION}

@app.post("/enforce")
async def enforce(request: Request, auth: HTTPAuthorizationCredentials = Depends(security)):
    """
    Core enforcement endpoint.
    Expects 'Authorization: Bearer <JWT>'
    """
    token = auth.credentials
    
    try:
        # 1. JWT Validation (Fail-Closed)
        payload = jwt.decode(
            token, 
            settings.JWT_SECRET_KEY, 
            algorithms=[settings.JWT_ALGORITHM]
        )
        
        jti = payload.get("jti")
        sub = payload.get("sub", "unknown")
        
        if not jti:
            await log_decision(request, DecisionOutcome.INVALID_TOKEN, "Missing JTI in token", sub)
            raise HTTPException(status_code=400, detail="Invalid token: missing JTI")

        # 2. Replay Protection
        if replay_guard.is_replay(jti):
            await log_decision(request, DecisionOutcome.REPLAY_DETECTED, "Replayed token detected", sub)
            raise HTTPException(status_code=403, detail="Replay attack detected")

        # 3. Decision Telemetry (ALLOW)
        await log_decision(request, DecisionOutcome.ALLOW, "Policy enforced successfully", sub)
        
        return {
            "decision": "ALLOW",
            "request_id": request.state.request_id,
            "subject": sub
        }

    except JWTError as e:
        await log_decision(request, DecisionOutcome.DENY, f"JWT Validation failed: {str(e)}")
        raise HTTPException(status_code=401, detail=f"Invalid token: {str(e)}")
    except Exception as e:
        await log_decision(request, DecisionOutcome.DENY, f"System error during enforcement: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal enforcement error")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
