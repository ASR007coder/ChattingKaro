# chattingKaro/backend/app/services/heartbeat.py


import time

from backend.core.config import setting
from backend.app.services.rooms.visitor_session import VisitorSessionRoom


HEARTBEAT_INTERVAL = setting.HEARTBEAT_INTERVAL
INACTIVITY_THRESHOLD = setting.INACTIVITY_THRESHOLD

class HeartbeatService:

    def __init__(self, visitor_room: VisitorSessionRoom):
        self.visitor_room = visitor_room

    async def update_heartbeat(self, session_id: str,session:dict) -> bool:
       

            if not session:
                return False

            if session.get("status") == "ended":
                return False

            current_time = int(time.time())

            await self.visitor_room.update_heartbeat(
                session_id=session_id,
                timestamp=current_time
            )

            return True

       
