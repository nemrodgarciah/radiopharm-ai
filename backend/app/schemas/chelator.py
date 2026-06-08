from pydantic import BaseModel
from typing import Optional


class ChelatorResponse(BaseModel):
    id: str
    name: str
    smiles: str
    mol_formula: Optional[str] = None
    donor_atoms: Optional[int] = None
    denticity: Optional[int] = None
    compatible_isotopes: list[str] = []
    log_p: Optional[float] = None
    mw: Optional[float] = None
    synthetic_accessibility_score: Optional[float] = None


class GenerateChelatorRequest(BaseModel):
    isotope: str
    constraints: dict = {}


class GenerateChelatorResponse(BaseModel):
    candidates: list[ChelatorResponse]
