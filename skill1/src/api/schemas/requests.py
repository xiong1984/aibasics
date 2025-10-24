"""
API request schemas.
"""

from typing import List, Optional
from pydantic import BaseModel, Field, validator


class UserCreate(BaseModel):
    """User creation request schema."""

    username: str = Field(..., min_length=3, max_length=50, regex=r'^[a-zA-Z0-9_]+$')
    email: Optional[str] = Field(None, regex=r'^[^@]+@[^@]+\.[^@]+$')
    password: str = Field(..., min_length=8)
    preferences: Optional[dict] = None


class UserUpdate(BaseModel):
    """User update request schema."""

    email: Optional[str] = Field(None, regex=r'^[^@]+@[^@]+\.[^@]+$')
    preferences: Optional[dict] = None


class StyleProfileCreate(BaseModel):
    """Style profile creation request schema."""

    profile_name: str = Field(..., min_length=1, max_length=100)
    writing_samples: List[str] = Field(..., min_items=5, max_items=100)
    description: Optional[str] = Field(None, max_length=500)

    @validator('writing_samples')
    def validate_samples(cls, v):
        """Validate writing samples."""
        for i, sample in enumerate(v):
            if len(sample.strip()) < 50:
                raise ValueError(f"Sample {i+1} is too short (minimum 50 characters)")
        return v


class StyleProfileUpdate(BaseModel):
    """Style profile update request schema."""

    profile_name: Optional[str] = Field(None, min_length=1, max_length=100)
    writing_samples: Optional[List[str]] = Field(None, min_items=1, max_items=50)
    description: Optional[str] = Field(None, max_length=500)
    increment_training: bool = True


class ContentGenerateRequest(BaseModel):
    """Content generation request schema."""

    user_id: str
    style_profile_id: str
    original_text: str = Field(..., min_length=10, max_length=10000)
    content_type: str = Field(..., regex=r'^(life_sharing|product_review|opinion|promotion)$')
    target_platforms: List[str] = Field(..., min_items=1, regex=r'^(weibo|wechat_moments|linkedin|twitter|zhihu)$')
    tone_preference: Optional[str] = Field(None, regex=r'^(casual|professional|enthusiastic|neutral|humorous)$')
    custom_instructions: Optional[str] = Field(None, max_length=500)
    include_hashtags: bool = True
    include_mentions: bool = False


class ContentUpdateRequest(BaseModel):
    """Content update request schema."""

    platform_modifications: Optional[dict] = None
    feedback: Optional[str] = Field(None, max_length=1000)
    regenerates_platforms: Optional[List[str]] = None


class ContentPublishRequest(BaseModel):
    """Content publish request schema."""

    platforms: List[str] = Field(..., min_items=1, regex=r'^(weibo|wechat_moments|linkedin|twitter|zhihu)$')
    schedule_time: Optional[str] = None
    media_files: Optional[List[str]] = None


class StyleAnalysisRequest(BaseModel):
    """Style analysis request schema."""

    text: str = Field(..., min_length=50, max_length=5000)
    analysis_depth: str = Field("detailed", regex=r'^(basic|detailed|comprehensive)$')
    include_suggestions: bool = True
    comparison_profile_id: Optional[str] = None


class QualityAssessmentRequest(BaseModel):
    """Quality assessment request schema."""

    content_id: str
    platform_contents: dict
    assessment_criteria: Optional[List[str]] = Field(
        None,
        regex=r'^(style_consistency|grammar_correctness|platform_compliance|engagement_potential|readability)$'
    )
    style_profile_id: Optional[str] = None


class PlatformTemplateCreate(BaseModel):
    """Platform template creation request schema."""

    platform_name: str = Field(..., min_length=1, max_length=50)
    platform_code: str = Field(..., min_length=2, max_length=20)
    constraints: dict
    formatting_rules: dict
    hashtag_rules: dict
    media_rules: dict


class LoginRequest(BaseModel):
    """Login request schema."""

    username: str
    password: str


class RegisterRequest(UserCreate):
    """Registration request schema."""

    pass


class TokenRefreshRequest(BaseModel):
    """Token refresh request schema."""

    refresh_token: str