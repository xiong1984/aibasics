"""
Utilities module.
"""

from .logging import get_logger, setup_logging, LoggerMixin
from .exceptions import (
    WritingAssistantException,
    ValidationError,
    StyleProfileError,
    InsufficientSamplesError,
    ContentGenerationError,
    PlatformAdaptationError,
    QualityAssessmentError,
    AuthenticationError,
    AuthorizationError,
    ResourceNotFoundError,
    ExternalServiceError,
    ConfigurationError
)

__all__ = [
    "get_logger",
    "setup_logging",
    "LoggerMixin",
    "WritingAssistantException",
    "ValidationError",
    "StyleProfileError",
    "InsufficientSamplesError",
    "ContentGenerationError",
    "PlatformAdaptationError",
    "QualityAssessmentError",
    "AuthenticationError",
    "AuthorizationError",
    "ResourceNotFoundError",
    "ExternalServiceError",
    "ConfigurationError"
]