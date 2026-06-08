import uuid
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from app.db.base import Base


class ResearchLog(Base):
    __tablename__ = "research_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    module = Column(String(100), nullable=False)
    workflow_id = Column(UUID(as_uuid=True), ForeignKey("workflows.id"), nullable=True)
    content = Column(Text)
    vault_path = Column(String(500))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
