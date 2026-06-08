from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class IngestRequest(BaseModel):
    url: str
    source: Optional[str] = None


class LiteratureResponse(BaseModel):
    id: str
    title: str
    authors: list[str] = []
    journal: Optional[str] = None
    year: Optional[int] = None
    doi: Optional[str] = None
    url: Optional[str] = None
    abstract: Optional[str] = None
    key_findings: Optional[str] = None
    tags: list[str] = []
    source: Optional[str] = None
    created_at: datetime


class SearchParams(BaseModel):
    q: str = ""
    page: int = 1
    limit: int = 20
