from app.tasks import celery_app


@celery_app.task
def generate_chelator(isotope: str, constraints: dict):
    return {"status": "not_implemented", "isotope": isotope}
