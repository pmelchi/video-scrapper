"""
Application configuration
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    """Application settings"""
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
    )
    
    app_name: str = "Video Scraper"
    api_version: str = "v1"
    
    # Paths
    download_dir: str = "/app/downloads"
    queue_dir: str = "/app/queue"
    queue_file: str = "/app/queue/queue.json"
    completed_file: str = "/app/queue/completed.json"
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000


settings = Settings()
