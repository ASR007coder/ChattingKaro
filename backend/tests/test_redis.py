
import asyncio

from backend.core.redis import create_redis_client


async def test_redis_connection():
    redis_client = create_redis_client()

    try:
        response = await redis_client.ping()

        if response:
            print("Redis connection successful!")
        else:
            print("Redis connection failed!")

    finally:
        await redis_client.aclose()


if __name__ == "__main__":
    asyncio.run(test_redis_connection())
