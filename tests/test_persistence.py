import os
import sqlite3
import time
from app.core.security import ReplayGuard
from app.core.config import settings

def test_restart_survivability():
    db_path = "./data/test_persistence.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    
    # 1. Start guard and record a JTI
    guard = ReplayGuard(db_path=db_path)
    jti = "test-jti-123"
    assert guard.is_replay(jti) is False
    
    # 2. Simulate "Restart" by creating a new instance of guard pointing to same DB
    new_guard = ReplayGuard(db_path=db_path)
    
    # 3. Verify it still knows about the JTI
    assert new_guard.is_replay(jti) is True
    print("[SUCCESS] Restart survivability verified. JTI persisted across guard instances.")

if __name__ == "__main__":
    test_restart_survivability()
