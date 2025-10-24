"""
JWT authentication and authorization middleware.
"""

import jwt
from datetime import datetime, timedelta
from typing import Optional, Dict, Any

from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from src.config.settings import settings
from src.utils.logging import get_logger
from src.utils.exceptions import AuthenticationError, AuthorizationError

logger = get_logger(__name__)

# HTTP Bearer scheme for token extraction
security = HTTPBearer()


class JWTManager:
    """JWT token manager."""

    def __init__(self):
        self.secret_key = settings.SECRET_KEY
        self.algorithm = settings.ALGORITHM
        self.expire_minutes = settings.ACCESS_TOKEN_EXPIRE_MINUTES

    def create_access_token(
        self,
        data: Dict[str, Any],
        expires_delta: Optional[timedelta] = None
    ) -> str:
        """Create JWT access token."""
        to_encode = data.copy()

        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.expire_minutes)

        to_encode.update({"exp": expire})

        try:
            encoded_jwt = jwt.encode(
                to_encode,
                self.secret_key,
                algorithm=self.algorithm
            )
            return encoded_jwt
        except Exception as e:
            logger.error(f"Error creating JWT token: {e}")
            raise AuthenticationError("Failed to create access token")

    def verify_token(self, token: str) -> Dict[str, Any]:
        """Verify and decode JWT token."""
        try:
            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=[self.algorithm]
            )
            return payload
        except jwt.ExpiredSignatureError:
            raise AuthenticationError("Token has expired")
        except jwt.JWTError:
            raise AuthenticationError("Invalid token")
        except Exception as e:
            logger.error(f"Error verifying JWT token: {e}")
            raise AuthenticationError("Failed to verify token")

    def decode_token_without_verification(self, token: str) -> Optional[Dict[str, Any]]:
        """Decode token without verification (for debugging only)."""
        try:
            return jwt.decode(token, options={"verify_signature": False})
        except Exception as e:
            logger.error(f"Error decoding token without verification: {e}")
            return None


# Global JWT manager instance
jwt_manager = JWTManager()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> Dict[str, Any]:
    """Get current authenticated user from JWT token."""
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        payload = jwt_manager.verify_token(credentials.credentials)
        user_id: str = payload.get("sub")
        if user_id is None:
            raise AuthenticationError("Invalid token payload")

        return {
            "user_id": user_id,
            "username": payload.get("username"),
            "email": payload.get("email"),
            "exp": payload.get("exp")
        }
    except AuthenticationError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )
    except Exception as e:
        logger.error(f"Unexpected error in authentication: {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication failed",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_optional_current_user(
    authorization: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    """Get current user optionally (doesn't raise HTTPException)."""
    if not authorization:
        return None

    try:
        # Extract token from "Bearer <token>" format
        if not authorization.startswith("Bearer "):
            return None

        token = authorization.split(" ")[1]
        payload = jwt_manager.verify_token(token)

        user_id: str = payload.get("sub")
        if user_id is None:
            return None

        return {
            "user_id": user_id,
            "username": payload.get("username"),
            "email": payload.get("email"),
            "exp": payload.get("exp")
        }
    except Exception:
        return None


def require_permissions(required_permissions: list):
    """Decorator to require specific permissions."""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            # This would typically check against user permissions from a database
            # For now, we'll implement a basic version
            user = kwargs.get("current_user")
            if not user:
                raise AuthorizationError("Authentication required")

            # TODO: Implement actual permission checking
            # For now, assume all authenticated users have all permissions
            return await func(*args, **kwargs)
        return wrapper
    return decorator


def create_user_token(user_data: Dict[str, Any]) -> Dict[str, Any]:
    """Create JWT token for user."""
    token_data = {
        "sub": user_data.get("user_id"),
        "username": user_data.get("username"),
        "email": user_data.get("email"),
        "iat": datetime.utcnow(),
        "type": "access"
    }

    access_token = jwt_manager.create_access_token(token_data)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        "user": user_data
    }