from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter(prefix="/targets", tags=["targets"])


@router.get("")
async def list_targets(q: str = "", cancer_type: str = "", page: int = 1, limit: int = 20, db: AsyncSession = Depends(get_db)):
    return {"results": [], "total": 0, "page": page}


@router.get("/{target_id}")
async def get_target(target_id: str, db: AsyncSession = Depends(get_db)):
    return {"id": target_id, "name": "Placeholder"}


@router.get("/{target_id}/matches")
async def get_target_matches(target_id: str, db: AsyncSession = Depends(get_db)):
    return {"target_id": target_id, "pairs": []}
