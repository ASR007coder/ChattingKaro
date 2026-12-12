# # chattingKaro/backend\app\routers/heartbeat.py


#  this file is responsible for heartbeat checking which is coming from the frontend 


import hashlib
import hmac

from fastapi import APIRouter, Request, Header, HTTPException
from redis.exceptions import RedisError

from backend.app.services.rooms.visitor_session import VisitorSessionRoom
from backend.app.services.heartbeat import HeartbeatService


router = APIRouter()

@router.post("/api/v1/session/heartbeat")
async def send_heartbeat(session_id : str ,request : Request,authorization: str | None = Header(default=None)) :

    if not authorization or not authorization.startswith("Bearer ") : 
        raise HTTPException(status_code=401,detail="Missing or invalid authorization token.")

    session_token = authorization.removeprefix("Bearer ").strip()

    if not session_token :
        raise HTTPException(status_code=401,detail="Missing or invalid authorization token.")

    redis = request.app.state.redis

    visitor_room  = VisitorSessionRoom(redis)
    heartbeat = HeartbeatService(visitor_room)

    try : 
        session = await visitor_room.get_session(session_id)

        if not session:
                raise HTTPException(
                status_code=404,
                detail="Visitor session not found or expired."
            )
       

        received_token_hash = hashlib.sha256(session_token.encode("utf-8")).hexdigest()

        stored_token_hash = session.get("token_hash", "")

        if not hmac.compare_digest(received_token_hash,stored_token_hash):
            raise HTTPException(
                status_code=401,
                detail="Invalid session token."
            )

     
        if session.get("status") == "ended":
            raise HTTPException(
                status_code=409,
                detail="Session has already ended."
            )

    
        updated = await heartbeat.update_heartbeat(session_id=session_id,session=session)


        if not updated:
            raise HTTPException(
                status_code=409,
                detail="Unable to update heartbeat for this session."
            )

   
        return {
            "message": "Heartbeat received successfully."
        }



    except RedisError : 
        raise HTTPException(status_code=503,detail = "Unable to process heartbeat.")
         
