import redis
import os

# Connect to Redis
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=0,
    decode_responses=True
)

CACHE_EXPIRATION_SECONDS = 600  # 10 minutes

def get_cached_response(query: str) -> str | None:
    return redis_client.get(query)

def set_cached_response(query: str, response: str) -> None:
    redis_client.setex(query, CACHE_EXPIRATION_SECONDS, response)
