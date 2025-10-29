import os
from typing import ClassVar
from pydantic_settings import BaseSettings  # for Pydantic v2

class Settings(BaseSettings):
    BASE_DIR: ClassVar[str] = os.path.dirname(__file__)  # ✅ added annotation

    MODEL_PATH: str = os.getenv("MODEL_PATH", os.path.join(BASE_DIR, "model", "model.pkl"))
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", os.path.join(BASE_DIR, "uploads"))
    MAX_FILE_MB: int = 50

# Ensure upload directory exists
os.makedirs(Settings().UPLOAD_DIR, exist_ok=True)

settings = Settings()
print(f"[CONFIG] MODEL_PATH resolved to: {settings.MODEL_PATH}")
