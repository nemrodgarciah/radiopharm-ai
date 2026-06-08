from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter(prefix="/workflows", tags=["workflows"])


@router.post("")
async def create_workflow(target_id: str = "", db: AsyncSession = Depends(get_db)):
    return {"id": "placeholder", "status": "DRAFT"}


@router.get("")
async def list_workflows(db: AsyncSession = Depends(get_db)):
    return {"workflows": []}


@router.get("/{workflow_id}")
async def get_workflow(workflow_id: str, db: AsyncSession = Depends(get_db)):
    return {"id": workflow_id, "status": "DRAFT"}


@router.post("/{workflow_id}/step")
async def advance_workflow(workflow_id: str, action: str = "", db: AsyncSession = Depends(get_db)):
    return {"id": workflow_id, "action": action, "status": "PROCESSING"}
