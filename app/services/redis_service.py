import redis.asyncio as redis
from app.core.config import settings

redis_client=redis.from_url(settings.redis_url,decode_responses=True)


async def seed_event(event_id:str,total_seats:int):
    await redis_client.set(f"seats:{event_id}",total_seats)
    await redis_client.delete(f"status_cache:{event_id}")


async def get_event_seats(event_id:str):
    seats=await redis_client.get(f"seats:{event_id}")
    if seats is None:
        return None,"not_found"
    return int(seats)


async def reserve_seats(event_id:str,seats:int):
    key=f"seats:{event_id}"
    available=await redis_client.get(key)
    if available is None:
        return -1
    available=int(available)
    if available<seats:
        return -2
    remaining=available-seats
    await redis_client.set(key,remaining)
    return remaining

async def refund_seats(event_id:str,seats: int):
    key=f"seats:{event_id}"
    await redis_client.incrby(key,seats)