import sqlite3
import time
from .config import settings

class ReplayGuard:
    def __init__(self, db_path: str = "./data/insightbridge.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS jti_cache (
                    jti TEXT PRIMARY KEY,
                    expires_at INTEGER
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_expires_at ON jti_cache(expires_at)")
            conn.commit()

    def is_replay(self, jti: str) -> bool:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT 1 FROM jti_cache WHERE jti = ?", (jti,))
            if cursor.fetchone():
                return True
            
            # Record it
            expiry = int(time.time()) + settings.REPLAY_WINDOW_SECONDS
            conn.execute("INSERT INTO jti_cache (jti, expires_at) VALUES (?, ?)", (jti, expiry))
            conn.commit()
            return False

    def cleanup(self):
        now = int(time.time())
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM jti_cache WHERE expires_at < ?", (now,))
            conn.commit()

replay_guard = ReplayGuard()
