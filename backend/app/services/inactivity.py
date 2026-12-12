# chattingKaro/backend/app/services/inactivity.py
import asyncio
import time

from redis.exceptions import RedisError

from backend.core.config import setting
from backend.app.services.rooms.visitor_session import VisitorSessionRoom


INACTIVITY_CHECK_INTERVAL = 60


class InactivityService:

    def __init__(self, visitor_room: VisitorSessionRoom):
        self.visitor_room = visitor_room

    async def check_inactive_sessions(self):

        current_time = int(time.time())
        deleted_count = 0

        async for session_id, session in self.visitor_room.iter_sessions():

            status = session.get("status")

            if status not in {"idle", "searching", "chatting"}:
                continue

            deleted = await self.visitor_room.delete_if_inactive(
                session_id=session_id,
                current_time=current_time,
                threshold=setting.INACTIVITY_THRESHOLD,
            )

            if deleted:
                deleted_count += 1
                print(f"Inactive session deleted: {session_id}")

        return deleted_count

    async def run(self):

        while True:
            try:
                deleted_count = await self.check_inactive_sessions()

                if deleted_count:
                    print(f"Total inactive sessions deleted: {deleted_count}")

            except RedisError:
                print("Redis error during inactivity monitoring")

            await asyncio.sleep(INACTIVITY_CHECK_INTERVAL)














