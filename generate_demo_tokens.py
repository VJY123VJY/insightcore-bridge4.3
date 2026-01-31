import time
from jose import jwt
import uuid
from app.core.config import settings

def create_token(sub: str, jti: str = None, expires_in: int = 3600):
    now = int(time.time())
    payload = {
        "sub": sub,
        "iat": now,
        "exp": now + expires_in,
        "jti": jti or str(uuid.uuid4())
    }
    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

if __name__ == "__main__":
    valid_token = create_token("user_123")
    with open("demo_token.txt", "w") as f:
        f.write(valid_token)
    
    print("\n" + "="*60)
    print("🚀 INSIGHTBRIDGE DEMO TOKEN GENERATOR")
    print("="*60)
    print("\n✅ VALID TOKEN:")
    print(valid_token)
    print("\n� TOKEN SAVED TO: demo_token.txt")
    print("\n" + "="*60)
    print("💡 QUICK SHIFT + CLICK:")
    print("1. Copy the token above (BE CAREFUL not to copy newlines).")
    print("2. Or open demo_token.txt and copy from there.")
    print("3. Go to http://127.0.0.1:8000/docs")
    print("4. Click 'Authorize' -> Paste token -> 'Authorize'")
    print("="*60 + "\n")
