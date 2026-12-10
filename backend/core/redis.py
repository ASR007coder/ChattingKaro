# # chattingKaro/backend/core/config.py


from redis.asyncio import Redis

from backend.core.config import setting


def create_redis_client() -> Redis:
    return Redis.from_url(
        setting.REDIS_URL,
        encoding="utf-8",
        decode_responses=True,
        socket_connect_timeout=5,
        socket_timeout=5,
        health_check_interval=30,
    )

