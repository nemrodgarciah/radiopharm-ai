import uuid
from sqlalchemy import Column, String, Integer, Text, DateTime, func
from pgvector.sqlalchemy import Vector
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app.db.base import Base


class LiteratureEntry(Base):
    __tablename__ = "literature_entries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(500), nullable=False)
    authors = Column(JSONB, default=list)
    journal = Column(String(255))
    year = Column(Integer)
    doi = Column(String(255))
    url = Column(Text)
    abstract = Column(Text)
    key_findings = Column(Text)
    extracted_entities = Column(JSONB, default=dict)
    embedding = Column(Vector(384))
    tags = Column(JSONB, default=list)
    source = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
