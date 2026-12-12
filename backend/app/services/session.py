# chattingKaro/backend/app/services/session.py

import uuid
import secrets

def generate_session_id() -> str:
    return str(uuid.uuid4())

def generate_session_token() -> str : 
    return secrets.token_urlsafe(32)