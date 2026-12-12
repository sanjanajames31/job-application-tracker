from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Base properties shared across schemas
class JobBase(BaseModel):
    company: str
    role: str
    status: str = "Applied"
    interview_date: Optional[datetime] = None

# Used when creating a new application
class JobCreate(JobBase):
    pass

# Used when updating status or interview date
class JobUpdate(BaseModel):
    status: Optional[str] = None
    interview_date: Optional[datetime] = None

# Used when returning data from the API
class JobResponse(JobBase):
    id: int

    class Config:
        from_attributes = True
