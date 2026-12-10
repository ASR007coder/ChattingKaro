# chattingKaro/backend/main.py


from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.core.redis import create_redis_client


# importing router
from backend.app.routers.health import router as healthRouter


@asynccontextmanager
async def lifespan(app: FastAPI):
    redis_client = create_redis_client()

    try:
        await redis_client.ping()
        print("Redis connected successfully")

        app.state.redis = redis_client

        yield

    finally:
        await redis_client.aclose()
        print("Redis connection closed")


app = FastAPI(lifespan=lifespan)

app.include_router(healthRouter)
@app.get("/")
async def root():
    return {"message": "API is working"}
