"""
Application settings and configuration management.
"""

import os
from typing import List, Optional
from pydantic import BaseSettings, validator


class Settings(BaseSettings):
    """Application settings."""

    # Application
    APP_NAME: str = "AI Personal Writing Assistant"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    ALLOWED_HOSTS: List[str] = ["*"]

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./data/app.db"
    DATABASE_ECHO: bool = False

    # Redis (optional)
    REDIS_URL: Optional[str] = None

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # AI/ML Settings
    SPACY_MODEL: str = "en_core_web_md"
    SENTENCE_TRANSFORMER_MODEL: str = "all-MiniLM-L6-v2"
    MAX_CONTENT_LENGTH: int = 10000
    MAX_TRAINING_SAMPLES: int = 100

    # Quality Thresholds
    DEFAULT_QUALITY_THRESHOLD: float = 0.8
    STYLE_SIMILARITY_THRESHOLD: float = 0.85
    GRAMMAR_CORRECTNESS_THRESHOLD: float = 0.95
    PLATFORM_COMPLIANCE_THRESHOLD: float = 0.9

    # Performance
    MAX_CONCURRENT_USERS: int = 100
    RESPONSE_TIMEOUT_SECONDS: int = 30

    # File Storage
    DATA_DIR: str = "./data"
    MODELS_DIR: str = "./data/models"
    TEMPLATES_DIR: str = "./data/templates"

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: Optional[str] = None

    @validator("ALLOWED_HOSTS", pre=True)
    def parse_allowed_hosts(cls, v):
        """Parse ALLOWED_HOSTS from string or list."""
        if isinstance(v, str):
            return [host.strip() for host in v.split(",")]
        return v

    @validator("SECRET_KEY", pre=True)
    def validate_secret_key(cls, v):
        """Validate that SECRET_KEY is not the default value."""
        if v == "your-secret-key-change-in-production" and not os.getenv("DEBUG"):
            raise ValueError(
                "SECRET_KEY must be set to a secure value in production"
            )
        return v

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Create settings instance
settings = Settings()