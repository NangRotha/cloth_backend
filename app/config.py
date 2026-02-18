import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./cloth.db"
    
    # JWT
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Google OAuth
    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    
    # Bakong KHQR
    BAKONG_API_URL: str = "https://api-bakong.nbc.gov.kh/v1"
    BAKONG_API_KEY: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()
