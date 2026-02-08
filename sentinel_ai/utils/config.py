import os
from dotenv import load_dotenv

# Load .env from project root
load_dotenv()

class Config:
    """Centralized configuration management for SENTINEL.AI"""
    
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-lite")
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present."""
        if not cls.GEMINI_API_KEY:
            return False, "GEMINI_API_KEY not found. Please add it to .env file or Settings page."
        return True, "Configuration valid"
    
    @classmethod
    def get_api_key(cls, session_key=None):
        """Get API key with session override support."""
        return session_key or cls.GEMINI_API_KEY
    
    @classmethod
    def reload(cls):
        """Reload configuration from environment."""
        load_dotenv(override=True)
        cls.GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
        cls.GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-lite")
