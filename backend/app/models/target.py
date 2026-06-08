import uuid
from sqlalchemy import Column, String, Float, Text, ForeignKey, DateTime, func
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app.db.base import Base


class Target(Base):
    __tablename__ = "targets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, index=True)
    gene_symbol = Column(String(50), index=True)
    protein_class = Column(String(100))
    aliases = Column(JSONB, default=list)
    description = Column(Text)
    uniprot_id = Column(String(50))
    cancer_types = Column(JSONB, default=list)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class TheranosticPair(Base):
    __tablename__ = "theranostic_pairs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    target_id = Column(UUID(as_uuid=True), ForeignKey("targets.id"), nullable=False)
    diagnostic_isotope = Column(String(50), nullable=False)
    therapeutic_isotope = Column(String(50), nullable=False)
    chelator = Column(String(100))
    linker_strategy = Column(String(255))
    clinical_trial_phase = Column(String(50))
    evidence_score = Column(Float, default=0.0)
    known_agents = Column(JSONB, default=list)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
