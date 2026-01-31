from jose import jwt, JWTError
from app.core.config import settings
import sys

# The token we tried to use in the curl command
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1c2VyX3Rlc3QiLCJpYXQiOjE3MzgyOTQyMzYsImV4cCI6MTczODI5NzgzNiwianRpIjoiY2ZmZGQwNWQtNmRhZS00ZmI1LWI2ZTgtYmVhY2Y3OTlmOTIyIn0.6q2e_b9-VxpMDOk_nuM01tl9O4T-EdnPJaZQxCx-qj0"

print(f"Server Secret: '{settings.JWT_SECRET_KEY}'")
print(f"Server Algo: '{settings.JWT_ALGORITHM}'")

try:
    payload = jwt.decode(
        token, 
        settings.JWT_SECRET_KEY, 
        algorithms=[settings.JWT_ALGORITHM]
    )
    print("SUCCESS: Token decoded.")
    print(payload)
except JWTError as e:
    print(f"ERROR: {e}")
    
# Generate a new token using server settings and try to decode it immediately
print("\n--- Generating new token with server settings ---")
new_token = jwt.encode({"sub": "test"}, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
print(f"New Token: {new_token}")
try:
    payload = jwt.decode(new_token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
    print("SUCCESS: New token decoded.")
except JWTError as e:
    print(f"ERROR with new token: {e}")
