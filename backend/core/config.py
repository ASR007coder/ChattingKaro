# # chattingKaro/backend/core/config.py

from pathlib import Path
from pydantic_settings import BaseSettings,SettingsConfigDict


ROOT = Path(__file__).resolve().parents[2]



class Settings(BaseSettings):
    REDIS_URL : str

    model_config = SettingsConfigDict(

        env_file = ROOT / ".env",
        env_file_encoding = "utf-8",
        extra="ignore",

    )

setting = Settings()