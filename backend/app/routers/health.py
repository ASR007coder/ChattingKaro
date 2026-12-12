# chattingKaro/backend\app\routers/health.py
# this file is responsible for maintaining a healthy connection 

from fastapi import APIRouter, Request, HTTPException
from backend.core.redis import create_redis_client

router = APIRouter()
@router.get("/health")
async def healthCheck():
    redis_client = create_redis_client()

    try : 
        await redis_client.ping()

        return {
            "status": "healthy",
            "message": "ChattingKaro API is working",
            "redis": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "message": "Redis connection failed"
            }
        )
