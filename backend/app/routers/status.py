# chattingKaro/backend\app\routers/status.py


import hashlib
import hmac

from fastapi import APIRouter, HTTPException, Request, Header
from redis.exceptions import RedisError

from backend.app.schemas.status import VisitorStatus
from backend.app.services.rooms.visitor_session import VisitorSessionRoom


router = APIRouter()


@router.get("/sessions/me/status")
async def get_session_status(session_id: str,request: Request,authorization: str | None = Header(default=None)):
    # checking that the authorization exist or not 


    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Missing or invalid authorization token."
        )

    #  session token extracting 
    token = authorization.removeprefix("Bearer ").strip()

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid session token."
        )

    #  Redis client connection 
    redis = request.app.state.redis
    visitor_room = VisitorSessionRoom(redis)

    try:
    #    finding the visitor session

        session = await visitor_room.get_session(session_id)

    except RedisError:
        # redis fault  

        
        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve visitor session."
        )

    #  the session exists or not

    if not session:
        raise HTTPException(
            status_code=404,
            detail="Visitor session not found or expired."
        )

    # Hash the received token

    received_token_hash = hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()

    # compare it with the stored token hash

    stored_token_hash = session.get("token_hash", "")

    if not hmac.compare_digest(
        received_token_hash,
        stored_token_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid session token."
        )

    # read and validate visitor status
    try:
        current_status = VisitorStatus(session.get("status"))
    except ValueError:
        raise HTTPException(
            status_code=500,
            detail="Invalid visitor status stored in Redis."
        )

    
    return {
        "session_id": session_id,
        "status": current_status.value
    }
