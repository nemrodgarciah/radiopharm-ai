from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    project_name: str = "Radiopharm AI"
    version: str = "0.1.0"
    debug: bool = True

    ai_backend: str = "ollama"
    ollama_base_url: str = "http://localhost:11434"

    database_url: str = "postgresql://radiopharm:radiopharm@localhost:5432/radiopharm"

    auth_secret: str = "change-me-to-a-random-secret"
    auth_algorithm: str = "HS256"
    auth_token_expire_minutes: int = 10080

    github_id: str = ""
    github_secret: str = ""
    google_client_id: str = ""
    google_client_secret: str = ""

    vault_path: str = "~/Secondbrain"

    redis_url: str = "redis://localhost:6379/0"

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
