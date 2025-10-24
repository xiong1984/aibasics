"""
Common API response schemas.
"""

from typing import Any, Dict, Generic, List, Optional, TypeVar, Union
from pydantic import BaseModel, Field

T = TypeVar('T')


class BaseResponse(BaseModel, Generic[T]):
    """Base response schema."""

    success: bool = True
    message: str = "Operation successful"
    data: Optional[T] = None


class ErrorResponse(BaseModel):
    """Error response schema."""

    success: bool = False
    error: str
    message: str
    error_code: Optional[str] = None
    details: Optional[Dict[str, Any]] = None


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated response schema."""

    items: List[T]
    total: int
    page: int
    size: int
    pages: int
    has_next: bool
    has_prev: bool


class ValidationErrorResponse(BaseModel):
    """Validation error response schema."""

    success: bool = False
    error: str = "Validation Error"
    message: str = "Input validation failed"
    details: Dict[str, List[str]] = {}


class HealthResponse(BaseModel):
    """Health check response schema."""

    status: str = "healthy"
    timestamp: float
    version: str
    database: Optional[str] = None
    redis: Optional[str] = None


class SuccessResponse(BaseResponse):
    """Simple success response."""

    success: bool = True
    message: str = "Operation completed successfully"


class CreatedResponse(BaseResponse):
    """Resource created response."""

    success: bool = True
    message: str = "Resource created successfully"
    data: Dict[str, Any]


class UpdatedResponse(BaseResponse):
    """Resource updated response."""

    success: bool = True
    message: str = "Resource updated successfully"
    data: Dict[str, Any]


class DeletedResponse(BaseResponse):
    """Resource deleted response."""

    success: bool = True
    message: str = "Resource deleted successfully"