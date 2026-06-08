from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter(prefix="/synthesize", tags=["synthesize"])


@router.post("/plan")
async def plan_synthesis(smiles: str = "", db: AsyncSession = Depends(get_db)):
    return {"routes": []}
