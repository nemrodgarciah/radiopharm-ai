from app.tasks import celery_app


@celery_app.task
def plan_synthesis(smiles: str):
    return {"status": "not_implemented"}
