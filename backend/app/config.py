from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Reads ../.env (repo root) when you run commands from backend/.
    # Real environment variables win over the file (that's how prod will work).
    model_config = SettingsConfigDict(env_file="../.env", extra="ignore")

    database_url: str
    redis_url: str = "redis://localhost:6379/0"


settings = Settings()