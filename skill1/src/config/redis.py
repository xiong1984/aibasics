"""
Redis configuration and caching utilities.
"""

import json
import pickle
from typing import Any, Optional, Union
from datetime import timedelta

import redis.asyncio as redis
from redis.asyncio import Redis

from src.config.settings import settings
from src.utils.logging import get_logger

logger = get_logger(__name__)

# Redis connection
redis_client: Optional[Redis] = None


async def get_redis() -> Optional[Redis]:
    """Get Redis client instance."""
    global redis_client

    if not settings.REDIS_URL:
        logger.warning("Redis URL not configured, caching disabled")
        return None

    if redis_client is None:
        try:
            redis_client = Redis.from_url(
                settings.REDIS_URL,
                encoding="utf-8",
                decode_responses=True
            )
            # Test connection
            await redis_client.ping()
            logger.info("Redis connection established")
        except Exception as e:
            logger.error(f"Failed to connect to Redis: {e}")
            redis_client = None

    return redis_client


class CacheManager:
    """Cache manager using Redis."""

    def __init__(self, redis_client: Optional[Redis] = None):
        self.redis_client = redis_client

    async def get(self, key: str) -> Optional[Any]:
        """Get value from cache."""
        if not self.redis_client:
            return None

        try:
            value = await self.redis_client.get(key)
            if value is None:
                return None

            # Try to deserialize as JSON first, then pickle
            try:
                return json.loads(value)
            except (json.JSONDecodeError, TypeError):
                try:
                    return pickle.loads(value.encode('latin1'))
                except (pickle.PickleError, TypeError, UnicodeDecodeError):
                    return value
        except Exception as e:
            logger.error(f"Error getting cache key {key}: {e}")
            return None

    async def set(
        self,
        key: str,
        value: Any,
        expire: Optional[Union[int, timedelta]] = None
    ) -> bool:
        """Set value in cache."""
        if not self.redis_client:
            return False

        try:
            # Serialize value
            if isinstance(value, (dict, list, str, int, float, bool)) or value is None:
                serialized_value = json.dumps(value, default=str)
            else:
                serialized_value = pickle.dumps(value).decode('latin1')

            # Set expiration
            if isinstance(expire, timedelta):
                expire = int(expire.total_seconds())

            result = await self.redis_client.set(key, serialized_value, ex=expire)
            return result
        except Exception as e:
            logger.error(f"Error setting cache key {key}: {e}")
            return False

    async def delete(self, key: str) -> bool:
        """Delete key from cache."""
        if not self.redis_client:
            return False

        try:
            result = await self.redis_client.delete(key)
            return result > 0
        except Exception as e:
            logger.error(f"Error deleting cache key {key}: {e}")
            return False

    async def exists(self, key: str) -> bool:
        """Check if key exists in cache."""
        if not self.redis_client:
            return False

        try:
            result = await self.redis_client.exists(key)
            return result > 0
        except Exception as e:
            logger.error(f"Error checking cache key {key}: {e}")
            return False

    async def clear_pattern(self, pattern: str) -> int:
        """Clear keys matching pattern."""
        if not self.redis_client:
            return 0

        try:
            keys = await self.redis_client.keys(pattern)
            if keys:
                deleted = await self.redis_client.delete(*keys)
                return deleted
            return 0
        except Exception as e:
            logger.error(f"Error clearing cache pattern {pattern}: {e}")
            return 0


# Global cache manager instance
cache_manager = CacheManager()


async def init_cache():
    """Initialize cache manager."""
    redis_client = await get_redis()
    cache_manager.redis_client = redis_client
    return redis_client is not None


# Cache key generators
def style_profile_cache_key(user_id: str, profile_name: str) -> str:
    """Generate cache key for style profile."""
    return f"style_profile:{user_id}:{profile_name}"


def content_cache_key(content_id: str) -> str:
    """Generate cache key for content."""
    return f"content:{content_id}"


def platform_template_cache_key(platform: str, template_type: str) -> str:
    """Generate cache key for platform template."""
    return f"platform_template:{platform}:{template_type}"


def user_session_cache_key(user_id: str) -> str:
    """Generate cache key for user session."""
    return f"user_session:{user_id}"