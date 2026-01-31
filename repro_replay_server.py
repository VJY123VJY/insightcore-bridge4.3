import requests
import generate_demo_tokens

BASE_URL = "http://127.0.0.1:8000"

def run_test():
    # 1. Generate Token
    token = generate_demo_tokens.create_token("user_repro")
    headers = {"Authorization": f"Bearer {token}"}
    
    # 2. First Request
    print("Sending First Request (Expect 200 ALLOW)...")
    try:
        resp = requests.post(f"{BASE_URL}/enforce", headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Body: {resp.text}")
    except Exception as e:
        print(f"Request failed: {e}")

    # 3. Second Request
    print("\nSending Second Request (Expect 403 REPLAY)...")
    try:
        resp = requests.post(f"{BASE_URL}/enforce", headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Body: {resp.text}")
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    run_test()
