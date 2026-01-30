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

    class Config:
        populate_by_name = True
