
# chattingKaro/backend/main.py

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.core.redis import create_redis_client

# Importing routers
from backend.app.routers.health import router as healthRouter

# Importing services
from backend.app.services.rooms.visitor_session import VisitorSessionRoom
from backend.app.services.inactivity import InactivityService


@asynccontextmanager
async def lifespan(app: FastAPI):
    redis_client = create_redis_client()
    inactivity_task = None

    try:
        await redis_client.ping()
        print("Redis connected successfully")

        app.state.redis = redis_client
        app.state.disconnect_tasks = {}

        # Initialize inactivity monitoring
        visitor_room = VisitorSessionRoom(redis_client)
        inactivity_service = InactivityService(visitor_room)

        inactivity_task = asyncio.create_task(
            inactivity_service.run()
        )

        yield

    finally:
        # Cancel inactivity monitoring
        if inactivity_task:
            inactivity_task.cancel()

            try:
                await inactivity_task
            except asyncio.CancelledError:
                pass

        # Cancel pending WebSocket cleanup tasks
        for task in app.state.disconnect_tasks.values():
            task.cancel()

        await redis_client.aclose()
        print("Redis connection closed")


app = FastAPI(lifespan=lifespan)

app.include_router(healthRouter)


@app.get("/")
async def root():
    return {"message": "API is working"}
