from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.chelator import GenerateChelatorRequest, GenerateChelatorResponse

router = APIRouter(prefix="/chelators", tags=["chelators"])


@router.get("")
async def list_chelators(isotope: str = "", page: int = 1, db: AsyncSession = Depends(get_db)):
    return {"results": [], "total": 0, "page": page}


@router.get("/{chelator_id}")
async def get_chelator(chelator_id: str, db: AsyncSession = Depends(get_db)):
    return {"id": chelator_id, "name": "Placeholder"}


@router.post("/generate", response_model=GenerateChelatorResponse)
async def generate_chelator(request: GenerateChelatorRequest, db: AsyncSession = Depends(get_db)):
    return GenerateChelatorResponse(candidates=[])
