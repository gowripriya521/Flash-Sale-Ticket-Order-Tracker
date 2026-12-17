import redis.asyncio as redis

r=redis.from_url("redis://localhost:6379",decode_responses=True)

async def seed_event(event_id,total_seats):
    await r.set(f"seats:{event_id}",total_seats)

async def get_seats(event_id):
    seats=await r.get(f"seats:{event_id}")
    if seats is None:
        return None
    return int(seats)

async def book_seats(event_id,seats):
    key=f"seats:{event_id}"
    available=await r.get(key)
    if available is None:
        return "Event not found"
    available=int(available)
    if seats>available:
        return "Not enough seats"
    remaining=available-seats
    await r.set(key,remaining)
    return remaining
