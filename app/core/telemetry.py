from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any
from enum import Enum

class DecisionOutcome(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    REPLAY_DETECTED = "REPLAY_DETECTED"
    INVALID_TOKEN = "INVALID_TOKEN"

class TelemetryEvent(BaseModel):
    version: str = "1.0.0"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    event_id: str
    request_id: str
    outcome: DecisionOutcome
    reason: Optional[str] = None
    subject: Optional[str] = None  # User or Service ID from JWT
    resource: str                  # Endpoint path
    client_ip: str
    metadata: Dict[str, Any] = {}

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
