from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter(prefix="/repurpose", tags=["repurpose"])


@router.post("/search")
async def repurpose_search(smiles: str = "", drugbank_id: str = "", db: AsyncSession = Depends(get_db)):
    return {"candidates": []}
