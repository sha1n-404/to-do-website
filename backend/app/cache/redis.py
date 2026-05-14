import redis
import json
import os

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=0,
    decode_responses=True
)

def get_tasks_cache(user_id: int):
    try:
        data = redis_client.get(f"tasks:{user_id}")
        if data:
            return json.loads(str(data))
        return None
    except Exception:
        return None

def set_tasks_cache(user_id: int, tasks: list):
    try:
        redis_client.setex(f"tasks:{user_id}", 60, json.dumps(tasks))
    except Exception:
        pass

def invalidate_tasks_cache(user_id: int):
    try:
        redis_client.delete(f"tasks:{user_id}")
    except Exception:
        pass