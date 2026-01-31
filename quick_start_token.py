import time
from jose import jwt
import uuid

# Configuration matching app/core/config.py
SECRET = "BHIV_SOVEREIGN_SECRET_DO_NOT_USE_IN_PROD"
ALGORITHM = "HS256"

def generate_token():
    now = int(time.time())
    jti = str(uuid.uuid4())
    payload = {
        "sub": "demo_user",
        "iat": now,
        "exp": now + 3600,  # 1 hour
        "jti": jti
    }
    token = jwt.encode(payload, SECRET, algorithm=ALGORITHM)
    
    print("\n" + "="*60)
    print("🔑 NEW DEMO TOKEN GENERATED")
    print("="*60)
    print(f"\nTOKEN:\n{token}")
    print("\n" + "="*60)
    print("🚀 HOW TO USE THIS TOKEN:")
    print("="*60)
    print("1. Copy the token above.")
    print("2. Go to http://127.0.0.1:8000/docs")
    print("3. Click the 'Authorize' button (top right).")
    print("4. Paste the token and click 'Authorize'.")
    print("   OR: Use it manually in the 'Authorization' header as:")
    print(f"   Bearer {token}")
    print("="*60 + "\n")

if __name__ == "__main__":
    generate_token()
