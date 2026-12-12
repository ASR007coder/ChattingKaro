# chattingKaro/backend/app/services/room/room_example.py
# Example 1: Visitor Session Room
VISITOR_SESSION_EXAMPLE = {
    "session_id": "visitor-123",
    "gender": "male",
    "status": "idle",
    "room_id": "",
    "token_hash": "example_sha256_hash",
    "last_heartbeat": "1796900000",
}


# Example 2: Matching Queue Room
MATCHING_QUEUE_EXAMPLE = [
    "visitor-123",
    "visitor-456",
    "visitor-789",
]


# Example 3: Chat Room
CHAT_ROOM_EXAMPLE = {
    "room_id": "room-abc123",
    "visitor_1": "visitor-123",
    "visitor_2": "visitor-456",
    "status": "active",
    "created_at": "1796900000",
}