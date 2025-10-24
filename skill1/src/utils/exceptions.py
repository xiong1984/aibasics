"""
Custom exceptions for the AI Writing Assistant.
"""

from typing import Dict, Any, Optional


class WritingAssistantException(Exception):
    """Base exception for all writing assistant errors."""

    def __init__(
        self,
        message: str,
        error_code: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.error_code = error_code
        self.details = details or {}
        super().__init__(message)

    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary for API responses."""
        return {
            "error": self.__class__.__name__,
            "message": self.message,
            "error_code": self.error_code,
            "details": self.details
        }


class ValidationError(WritingAssistantException):
    """Raised when input validation fails."""

    def __init__(self, message: str, field: Optional[str] = None):
        super().__init__(message, "VALIDATION_ERROR")
        if field:
            self.details["field"] = field


class StyleProfileError(WritingAssistantException):
    """Raised when style profile operations fail."""

    def __init__(self, message: str, profile_id: Optional[str] = None):
        super().__init__(message, "STYLE_PROFILE_ERROR")
        if profile_id:
            self.details["profile_id"] = profile_id


class InsufficientSamplesError(StyleProfileError):
    """Raised when there are insufficient training samples."""

    def __init__(self, min_required: int, current_count: int):
        message = (
            f"Insufficient training samples. "
            f"Minimum required: {min_required}, Current: {current_count}"
        )
        super().__init__(message)
        self.details.update({
            "min_required": min_required,
            "current_count": current_count
        })


class ContentGenerationError(WritingAssistantException):
    """Raised when content generation fails."""

    def __init__(
        self,
        message: str,
        platform: Optional[str] = None,
        content_id: Optional[str] = None
    ):
        super().__init__(message, "CONTENT_GENERATION_ERROR")
        if platform:
            self.details["platform"] = platform
        if content_id:
            self.details["content_id"] = content_id


class PlatformAdaptationError(WritingAssistantException):
    """Raised when platform adaptation fails."""

    def __init__(self, message: str, platform: str):
        super().__init__(message, "PLATFORM_ADAPTATION_ERROR")
        self.details["platform"] = platform


class QualityAssessmentError(WritingAssistantException):
    """Raised when quality assessment fails."""

    def __init__(self, message: str, quality_type: Optional[str] = None):
        super().__init__(message, "QUALITY_ASSESSMENT_ERROR")
        if quality_type:
            self.details["quality_type"] = quality_type


class AuthenticationError(WritingAssistantException):
    """Raised when authentication fails."""

    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, "AUTHENTICATION_ERROR")


class AuthorizationError(WritingAssistantException):
    """Raised when authorization fails."""

    def __init__(self, message: str = "Access denied"):
        super().__init__(message, "AUTHORIZATION_ERROR")


class ResourceNotFoundError(WritingAssistantException):
    """Raised when a requested resource is not found."""

    def __init__(self, resource_type: str, resource_id: str):
        message = f"{resource_type} with ID {resource_id} not found"
        super().__init__(message, "RESOURCE_NOT_FOUND")
        self.details.update({
            "resource_type": resource_type,
            "resource_id": resource_id
        })


class ExternalServiceError(WritingAssistantException):
    """Raised when external service calls fail."""

    def __init__(
        self,
        message: str,
        service: Optional[str] = None,
        status_code: Optional[int] = None
    ):
        super().__init__(message, "EXTERNAL_SERVICE_ERROR")
        if service:
            self.details["service"] = service
        if status_code:
            self.details["status_code"] = status_code


class ConfigurationError(WritingAssistantException):
    """Raised when there's a configuration error."""

    def __init__(self, message: str, config_key: Optional[str] = None):
        super().__init__(message, "CONFIGURATION_ERROR")
        if config_key:
            self.details["config_key"] = config_key