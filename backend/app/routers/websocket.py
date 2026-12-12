# chattingKaro/backend/app/routers/websocket.py

import asyncio

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from redis.exceptions import RedisError

from backend.app.services.rooms.visitor_session import VisitorSessionRoom
from backend.core.config import Settings


router = APIRouter()

RECONNECTION_GRACE_PERIOD = Settings.RECONNECTION_GRACE_PERIOD


async def cleanup_task(session_id : str , visitorroom : VisitorSessionRoom , disconnected_task : dict) : 

    try : 
        await asyncio.sleep(RECONNECTION_GRACE_PERIOD) 

        session = await visitorroom.get_session(session_id)

        if session and session.get("status") == "disconnected" :

            visitorroom.update_status(session_id,"ended")
            visitorroom.delete_session(session_id)

            print(f"Session permanently deleted: {session_id}")

    except asyncio.CancelledError:

        print("Cleanup cancel")
        raise

    except RedisError:
        print(f"Redis error during cleanup: {session_id}")

    finally : 

      
        current_task = asyncio.current_task()

        if disconnected_task.get(session_id) is current_task:
            disconnected_task.pop(session_id, None)

@router.websocket("/ws/{session_id}")
async def websocket_connection(websocket: WebSocket,session_id: str):


    redis = websocket.app.state.redis
    visitor_room = VisitorSessionRoom(redis)
    disconnect_tasks = websocket.app.state.disconnect_tasks

    await websocket.accept()


    pending_task = disconnect_tasks.pop(session_id, None)

    if pending_task:
        pending_task.cancel()

    try:
        session = await visitor_room.get_session(session_id)

        if not session:
            await websocket.close(code=1008)
            return

        if session.get("status") == "disconnected":
            await visitor_room.restore_after_reconnect(session_id)

        while True:
            message = await websocket.receive_text()
            await websocket.send_text(f"Received: {message}")

    except WebSocketDisconnect:
        print(f"WebSocket disconnected: {session_id}")

        try:
            await visitor_room.mark_disconnected(session_id)

            task = asyncio.create_task(
                cleanup_task(
                    session_id,
                    visitor_room,
                    disconnect_tasks,
                )
            )

            disconnect_tasks[session_id] = task

        except RedisError:
            print(f"Unable to update disconnected session: {session_id}")