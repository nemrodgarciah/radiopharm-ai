from app.tasks import celery_app


@celery_app.task
def search_repurpose(smiles: str):
    return {"status": "not_implemented"}
