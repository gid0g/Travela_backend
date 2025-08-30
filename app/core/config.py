import os
from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Travela API"
    environment: str = os.getenv("ENV", "development")
    debug: bool = environment != "production"

    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./travela.db")

    # Security
    secret_key: str = os.getenv("SECRET_KEY", "change-this-secret")
    access_token_expire_minutes: int = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")

    # File uploads
    media_root: str = os.getenv(
        "MEDIA_ROOT", os.path.join(os.getcwd(), "media"))
    profile_upload_dir: str = os.path.join(media_root, "profiles")


settings = Settings()

# Ensure upload directories exist at import time (safe in most contexts)
os.makedirs(settings.profile_upload_dir, exist_ok=True)


