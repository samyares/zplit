from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All application configuration, loaded and validated from the environment."""

    # --- Database ---
    DATABASE_URL: str

    # --- Auth / JWT (used in a later session) ---
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Tells pydantic-settings to also read a local .env file (for running
    # outside Docker). In Docker, real environment variables take precedence.
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


# A single, importable instance used everywhere: `from app.config import settings`
settings = Settings()
