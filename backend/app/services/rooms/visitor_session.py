# chattingKaro/backend/app/services/room/visitor_session.py

from redis.asyncio import Redis


class VisitorSessionRoom:

    def __init__(self, redis: Redis):
        self.redis = redis
        self.SESSION_TTL = 60 * 60 * 24

    async def create_session(self, session_id: str, data: dict):
        key = f"session:{session_id}"

        async with self.redis.pipeline(transaction=True) as pipe:
            pipe.hset(key, mapping=data)
            pipe.expire(key, self.SESSION_TTL)
            await pipe.execute()

    async def get_session(self, session_id: str):
        key = f"session:{session_id}"

        return await self.redis.hgetall(key)

    async def update_status(self, session_id: str, status: str):
        key = f"session:{session_id}"

        await self.redis.hset(
            key,
            "status",
            status
        )

    async def delete_session(self, session_id: str):
        key = f"session:{session_id}"

        await self.redis.delete(key)

    async def mark_disconnected(self,session_id : str) : 

        key = f"session:{session_id}"

        current_status = await self.redis.hget(key,"status")

        if current_status and current_status != "disconnected" :
            async with self.redis.pipeline(transaction=True) as pipe:

                pipe.hset(key,"status_before_disconnect",current_status)
                pipe.hset(key,"status","disconnected")
                await pipe.execute()


    async def restore_connection(self,session_id: str) : 

        key = f"session:{session_id}"

        previous_status = await self.redis.hget(key,"status_before_disconnect")

        if previous_status : 
            async with self.redis.pipeline(transaction=True) as pipe:

                pipe.hset(key,"status","status_before_disconnect")
                pipe.hdel(key,"status_before_disconnect")
                await pipe.execute()

    async def delete_if_inactive(self,session_id : str,current_time,threshold) : 


        key = f"session:{session_id}"

        script = """
        local status = redis.call('HGET', KEYS[1], 'status')
        local last_heartbeat = redis.call('HGET', KEYS[1], 'last_heartbeat')

        if not status or not last_heartbeat then
            return 0
        end

        if status ~= 'idle'
            and status ~= 'searching'
            and status ~= 'chatting' then
            return 0
        end

        local age = tonumber(ARGV[1]) - tonumber(last_heartbeat)

        if age >= tonumber(ARGV[2]) then
            return redis.call('DEL', KEYS[1])
        end

        return 0
        """

        result = await self.redis.eval(
            script,
            1,
            key,
            current_time,
            threshold,
        )

        return result == 1


    async def iter_sessions(self):
        async for key in self.redis.scan_iter(
            match="session:*",
            count=500,
        ):
            session_id = key.removeprefix("session:")
            session = await self.redis.hgetall(key)

            if session:
                yield session_id, session



























