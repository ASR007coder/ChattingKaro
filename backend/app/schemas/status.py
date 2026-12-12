# chattingKaro/backend/app/schemas/status.py
from enum import Enum 


    
class VisitorStatus(str, Enum):
    IDLE = "idle"
    SEARCHING = "searching"
    CHATTING = "chatting"
    DISCONNECTED = "disconnected"
    ENDED = "ended"






















