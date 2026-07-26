import os
from enum import Enum
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Environment(str, Enum):
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"


class AIProviderType(str, Enum):
    GEMINI = "gemini"
    OPENAI = "openai"
    CLAUDE = "claude"
    STUB = "stub"


class JobProviderType(str, Enum):
    STUB = "stub"
    ADZUNA = "adzuna"
    LINKEDIN = "linkedin"


class Settings(BaseSettings):
    # Core Application
    APP_NAME: str = "ApplAI Job Hunting Copilot"
    ENVIRONMENT: Environment = Environment.DEVELOPMENT
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"
    SECRET_KEY: str = "dev_secret_key_change_in_production_123456789"
    
    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./applai.db"
    # Example for PostgreSQL: "postgresql+asyncpg://applai:applai@localhost:5432/applai"
    
    # AI Config
    DEFAULT_AI_PROVIDER: AIProviderType = AIProviderType.STUB
    GEMINI_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    DAILY_TOKEN_BUDGET: int = 500000
    
    # Job Provider Config
    DEFAULT_JOB_PROVIDER: JobProviderType = JobProviderType.STUB
    ADZUNA_APP_ID: Optional[str] = None
    ADZUNA_APP_KEY: Optional[str] = None
    
    # Pipeline Parameters
    DEFAULT_SEARCH_HOURS: int = 6
    EXPANDED_SEARCH_HOURS: int = 24
    MIN_JOBS_THRESHOLD: int = 100
    MATCH_SCORE_THRESHOLD: float = 72.0
    
    # Storage
    STORAGE_DIR: str = "./storage"
    RESUME_STORAGE_DIR: str = "./storage/resumes"
    EXPORT_STORAGE_DIR: str = "./storage/exports"
    
    # CORS
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
