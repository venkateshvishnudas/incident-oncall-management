
from datetime import datetime
from pydantic import BaseModel
from enum import Enum

class IncidentState(str, Enum):
    OPEN = "open"
    ACK = "acknowledged"
    RESOLVED = "resolved"

class Incident(BaseModel):
    id: str
    title: str
    description: str
    state: IncidentState
    created_at: datetime
    updated_at: datetime

class RBACUser(BaseModel):
    id: str
    roles: list[str]

# Additional models for Alert, EscalationPolicy, Schedule, etc., would be defined here.
