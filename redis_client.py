import os
import redis.asyncio as redis
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    r = redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", 6379)),
        db=int(os.getenv("REDIS_DB", 0)),
        password=os.getenv("REDIS_PASSWORD", None),
        decode_responses=True,
        socket_timeout=5
    )
    # Test connection
    import asyncio
    asyncio.run(r.ping())
    logger.info("Connected to Redis (async)")
except Exception as e:
    logger.error(f"Redis connection failed: {e}")
    raise
