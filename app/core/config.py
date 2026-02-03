from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    PROJECT_NAME: str = "French Data API"
    API_V1_PREFIX: str = "/api/v1"
    DEBUG: bool = True
    
    # Database Settings
    DATABASE_URL: str = "sqlite:///./french.db"
    
    # SQLAlchemy Settings
    SQLALCHEMY_ECHO: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
