import uuid
from sqlalchemy import Column, String, Float, Integer, Text, DateTime, func
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app.db.base import Base


class Chelator(Base):
    __tablename__ = "chelators"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, index=True)
    smiles = Column(Text, nullable=False)
    mol_formula = Column(String(100))
    donor_atoms = Column(Integer)
    denticity = Column(Integer)
    compatible_isotopes = Column(JSONB, default=list)
    log_p = Column(Float)
    mw = Column(Float)
    synthetic_accessibility_score = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
