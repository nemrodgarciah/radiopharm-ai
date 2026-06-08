from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CreateBlueprintRequest(BaseModel):
    workflow_id: str


class BlueprintResponse(BaseModel):
    id: str
    workflow_id: str
    is_published: bool
    created_at: datetime
    report_pdf_url: Optional[str] = None
