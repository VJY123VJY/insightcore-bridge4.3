import json
import hmac
import hashlib
from app.core.config import settings
from app.core.telemetry import TelemetryEvent

class BucketSink:
    def __init__(self, log_path: str = settings.BUCKET_MOCK_PATH):
        self.log_path = log_path

    def _sign_payload(self, payload: str) -> str:
        # Simple HMAC signature to demonstrate 'signed' aspect without Sovereign Core internals
        return hmac.new(
            settings.JWT_SECRET_KEY.encode(),
            payload.encode(),
            hashlib.sha256
        ).hexdigest()

    async def emit(self, event: TelemetryEvent):
        event_data = event.model_dump_json()
        signature = self._sign_payload(event_data)
        
        log_entry = {
            "payload": event.model_dump(mode='json'),
            "signature": signature,
            "system": "InsightBridge",
            "integration": "Bucket"
        }
        
        try:
            with open(self.log_path, "a") as f:
                f.write(json.dumps(log_entry, default=str) + "\n")
        except Exception as e:
            # Fallback for Windows file locks or other I/O issues
            print(f"CRITICAL: Failed to write to bucket log: {e}")

bucket_sink = BucketSink()
