from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TargetResponse(BaseModel):
    id: str
    name: str
    gene_symbol: Optional[str] = None
    protein_class: Optional[str] = None
    description: Optional[str] = None
    uniprot_id: Optional[str] = None
    cancer_types: list[str] = []
    created_at: datetime


class TheranosticPairResponse(BaseModel):
    id: str
    target_id: str
    diagnostic_isotope: str
    therapeutic_isotope: str
    chelator: Optional[str] = None
    linker_strategy: Optional[str] = None
    clinical_trial_phase: Optional[str] = None
    evidence_score: float = 0.0
    known_agents: list[str] = []


class TargetSearchParams(BaseModel):
    q: Optional[str] = None
    cancer_type: Optional[str] = None
    page: int = 1
    limit: int = 20
