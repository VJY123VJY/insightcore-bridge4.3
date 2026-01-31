from app.core.security import replay_guard
import uuid
import time
import os

def test_replay():
    print(f"DB Path: {os.path.abspath(replay_guard.db_path)}")
    jti = str(uuid.uuid4())
    print(f"Testing JTI: {jti}")
    
    # First check (should be False)
    try:
        is_replay = replay_guard.is_replay(jti)
        print(f"First check: {is_replay} (Expected: False)")
    except Exception as e:
        print(f"First check FAILED: {e}")
        return

    # Second check (should be True)
    try:
        is_replay = replay_guard.is_replay(jti)
        print(f"Second check: {is_replay} (Expected: True)")
    except Exception as e:
        print(f"Second check FAILED: {e}")

if __name__ == "__main__":
    test_replay()
