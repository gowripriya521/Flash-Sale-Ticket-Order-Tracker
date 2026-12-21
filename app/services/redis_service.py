import redis.asyncio as redis
from app.core.config import settings


redis_client = redis.from_url(settings.redis_url,decode_responses=True)

# Atomic seat reservation using Lua
RESERVE_SCRIPT = redis_client.register_script(
    """
    local current = redis.call('GET', KEYS[1])

    if not current then
        return -1
    end

    local seats = tonumber(ARGV[1])
    local available = tonumber(current)

    if available < seats then
        return -2
    end

    local remaining = redis.call(
        'DECRBY',
        KEYS[1],
        seats
    )

    redis.call('DEL', KEYS[2])

    return remaining
    """
)

async def seed_event(event_id:str,total_seats:int):
    await redis_client.set(f"seats:{event_id}",total_seats)
    await redis_client.delete(f"status_cache:{event_id}")


async def get_event_seats(event_id:str):
    cache_key=f"status_cache:{event_id}"
    cached=await redis_client.get(cache_key)
    if cached is not None:
        return int(cached),"redis_cache"
    seats=await redis_client.get(f"seats:{event_id}")
    if seats is None:
        return None,"not_found"
    await redis_client.setex(cache_key,5,seats)
    return int(seats),"live_counter"


async def reserve_seats(event_id:str,seats:int):
    remaining=await RESERVE_SCRIPT(
        keys=[
            f"seats:{event_id}",
            f"status_cache:{event_id}"
        ],
        args=[seats]
    )
    return int(remaining)


async def refund_seats(event_id:str,seats:int):
    await redis_client.incrby(
        f"seats:{event_id}",
        seats
    )
    await redis_client.delete(
        f"status_cache:{event_id}"
    )