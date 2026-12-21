from fastapi import APIRouter,HTTPException,Query
from app.services.redis_service import seed_event,get_event_seats

router=APIRouter(prefix="/events",tags=["Events"])

@router.post("/{event_id}/seed")
async def seed_event_seats(
    event_id:str,
    total_seats:int=Query(default=50,ge=0)
):
    await seed_event(event_id,total_seats)
    return {
        "event_id":event_id,
        "available_seats":total_seats
    }

@router.get("/{event_id}/status")
async def event_status(event_id:str):
    seats,source=await get_event_seats(event_id)
    if seats is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )
    return {
        "event_id":event_id,
        "remaining_seats":seats,
        "source":source
    }
