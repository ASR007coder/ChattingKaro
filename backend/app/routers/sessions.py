# chattingKaro/backend\app\routers/session.py

import hashlib
import httpx

from fastapi import APIRouter, HTTPException, Request, status
from redis.exceptions import RedisError

from backend.app.schemas.session import VisitorSessionRequest
from backend.app.services.captcha import verify_captcha
from backend.app.services.session import (
    generate_session_id,
    generate_session_token,
)
from backend.app.services.rooms.visitor_session import VisitorSessionRoom


router = APIRouter(
    prefix="/api/v1/sessions",
    tags=["Sessions"]
)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_visitor_session(
    payload: VisitorSessionRequest,
    request: Request
):

   
    if payload.is_adult is not True:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You must be 18 or older."
        )

    # 2. Verify CAPTCHA
    try:
        captcha_valid = await verify_captcha(payload.captcha_token)

    except (httpx.HTTPError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="CAPTCHA verification service is unavailable."
        )

    if not captcha_valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CAPTCHA verification failed."
        )

    # 3. Generate visitor credentials
    session_id = generate_session_id()
    session_token = generate_session_token()

    # 4. Hash the session token
    token_hash = hashlib.sha256(
        session_token.encode("utf-8")
    ).hexdigest()

    # 5. Prepare visitor information
    visitor_data = {
        "session_id": session_id,
        "gender": payload.gender,
        "status": "idle",
        "room_id": "",
        "token_hash": token_hash,
    }

    # 6. Connect to Visitor Session Room
    redis = request.app.state.redis
    visitor_room = VisitorSessionRoom(redis)

    # 7. Save visitor information in Redis
    try:
        await visitor_room.create_session(
            session_id=session_id,
            data=visitor_data
        )

        # Session expiration: 24 hours
        await redis.expire(
            f"session:{session_id}",
            86400
        )

    except RedisError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Unable to create visitor session."
        )

    # 8. Return credentials to frontend
    return {
    "message": "Visitor session created successfully.",
    "session": {
        "session_id": session_id,
        "session_token": session_token,
        "gender": payload.gender,
        "status": "idle",
        "room_id": None,
        "expires_in": visitor_room.SESSION_TTL
    }
}