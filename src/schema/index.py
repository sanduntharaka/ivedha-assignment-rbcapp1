from typing import Any, Dict, List, Optional
from enum import Enum
from pydantic import BaseModel, Field


class ServiceStatus(str, Enum):
    UP = "UP"
    DOWN = "DOWN"


class HealthPayload(BaseModel):
    service_name: str = Field(..., min_length=1, examples=["httpd"])
    service_status: ServiceStatus = Field(..., examples=["UP"])
    host_name: str = Field(..., min_length=1, examples=["host1"])
    timestamp: Optional[str] = Field(
        alias="@timestamp", default=None, examples=["2024-10-01T12:00:00Z"])

    class Config:
        populate_by_name = True
