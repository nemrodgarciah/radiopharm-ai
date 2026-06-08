from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.session import async_engine
from app.db.base import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
