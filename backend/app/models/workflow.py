import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app.db.base import Base


class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    status = Column(String(50), default="DRAFT")
    target_id = Column(UUID(as_uuid=True), ForeignKey("targets.id"), nullable=True)
    literature_ids = Column(JSONB, default=list)
    chelator_ids = Column(JSONB, default=list)
    repurpose_candidates = Column(JSONB, default=list)
    synthesis_routes = Column(JSONB, default=list)
    blueprint_id = Column(UUID(as_uuid=True), ForeignKey("blueprints.id"), nullable=True)
    state_data = Column(JSONB, default=dict)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
