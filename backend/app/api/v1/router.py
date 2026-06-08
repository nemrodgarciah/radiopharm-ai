from fastapi import APIRouter
from app.api.v1.endpoints import (
    health,
    auth,
    literature,
    targets,
    chelators,
    repurpose,
    synthesize,
    workflows,
    blueprints,
)

router = APIRouter(prefix="/api/v1")

router.include_router(health.router)
router.include_router(auth.router)
router.include_router(literature.router)
router.include_router(targets.router)
router.include_router(chelators.router)
router.include_router(repurpose.router)
router.include_router(synthesize.router)
router.include_router(workflows.router)
router.include_router(blueprints.router)
