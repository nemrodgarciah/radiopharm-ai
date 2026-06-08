from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CreateWorkflowRequest(BaseModel):
    target_id: str


class WorkflowStepRequest(BaseModel):
    action: str


class WorkflowResponse(BaseModel):
    id: str
    status: str
    target_id: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
