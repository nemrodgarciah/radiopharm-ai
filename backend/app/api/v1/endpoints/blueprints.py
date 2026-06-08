from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter(prefix="/blueprints", tags=["blueprints"])


@router.post("")
async def create_blueprint(workflow_id: str = "", db: AsyncSession = Depends(get_db)):
    return {"id": "placeholder", "workflow_id": workflow_id}


@router.get("")
async def list_blueprints(db: AsyncSession = Depends(get_db)):
    return {"blueprints": []}


@router.get("/{blueprint_id}")
async def get_blueprint(blueprint_id: str, db: AsyncSession = Depends(get_db)):
    return {"id": blueprint_id}


@router.get("/{blueprint_id}/pdf")
async def download_blueprint_pdf(blueprint_id: str, db: AsyncSession = Depends(get_db)):
    return {"message": "PDF generation not yet implemented"}
