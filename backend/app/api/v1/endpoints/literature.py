from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.literature import IngestRequest, SearchParams

router = APIRouter(prefix="/literature", tags=["literature"])


@router.post("/ingest")
async def ingest_paper(request: IngestRequest, db: AsyncSession = Depends(get_db)):
    return {"message": "Ingestion queued", "url": request.url}


@router.get("/search")
async def search_literature(params: SearchParams = Depends(), db: AsyncSession = Depends(get_db)):
    return {"results": [], "total": 0, "page": params.page}


@router.get("/{literature_id}")
async def get_literature(literature_id: str, db: AsyncSession = Depends(get_db)):
    return {"id": literature_id, "title": "Placeholder"}
