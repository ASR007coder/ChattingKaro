# # chattingKaro/backend/core/config.py

from pathlib import Path
from pydantic_settings import BaseSettings,SettingsConfigDict


ROOT = Path(__file__).resolve().parents[2]



class Settings(BaseSettings):
    REDIS_URL : str
    TURNSTILE_SECRET_KEY: str
    HEARTBEAT_INTERVAL: int 
    INACTIVITY_THRESHOLD: int 
    RECONNECTION_GRACE_PERIOD : int

    model_config = SettingsConfigDict(

        env_file = ROOT / ".env",
        env_file_encoding = "utf-8",
        extra="ignore",

    )

setting = Settings()