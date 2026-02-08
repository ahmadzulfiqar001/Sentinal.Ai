import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "SENTINEL.AI"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Core API Key
    GEMINI_API_KEY: Optional[str] = os.getenv("GEMINI_API_KEY")
    
    # Model Config
    GEMINI_MODEL: str = "gemini-1.5-flash"
    
    class Config:
        env_file = ".env"

settings = Settings()

def validate_config():
    if not settings.GEMINI_API_KEY:
        return False, "GEMINI_API_KEY is missing from environment."
    return True, None
