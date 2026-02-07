import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    # Application settings
    app_name: str = "Todo Web App API"
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    api_v1_prefix: str = "/api/v1"

    # JWT settings
    jwt_secret: str = os.getenv("JWT_SECRET", "")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 15  # 15 minutes for better security

    # Database settings
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

    # CORS settings
    allowed_origins: list = [
        "http://localhost:3000",  # Next.js default
        "http://localhost:3001",  # Next.js with custom port
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
    ]

settings = Settings()