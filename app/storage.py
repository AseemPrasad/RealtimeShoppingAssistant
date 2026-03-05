import os
import redis
import json

# Connect to Redis (Railway will inject REDIS_URL automatically when you add a Redis service)
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)

def store_result(request_id: str, result: dict):
    """
    Store result in Redis with a TTL (time-to-live).
    Keys are namespaced as result:<request_id>.
    """
    redis_client.setex(f"result:{request_id}", 3600, json.dumps(result))  # expires in 1 hour

def get_result(request_id: str):
    """
    Retrieve result from Redis.
    """
    data = redis_client.get(f"result:{request_id}")
    if data:
        return json.loads(data)
    return None