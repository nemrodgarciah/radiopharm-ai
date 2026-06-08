from app.tasks import celery_app


@celery_app.task
def ingest_paper(url: str):
    return {"status": "not_implemented", "url": url}
