from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "InsightBridge Sovereign Gateway"
    VERSION: str = "4.3.0"
    API_V1_STR: str = "/api/v1"
    
    # Security
    JWT_SECRET_KEY: str = "BHIV_SOVEREIGN_SECRET_DO_NOT_USE_IN_PROD"
    JWT_ALGORITHM: str = "HS256"
    REPLAY_WINDOW_SECONDS: int = 300  # 5 minutes
    
    # Persistence
    DATABASE_URL: str = "sqlite:///./data/insightbridge.db"
    
    # Integration Mocking
    BUCKET_MOCK_PATH: str = "./data/bucket_telemetry.log"
    
    class Config:
        case_sensitive = True

settings = Settings()
