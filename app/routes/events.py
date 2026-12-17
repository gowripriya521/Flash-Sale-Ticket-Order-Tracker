from fastapi import APIRouter,HTTPException
from app.services.redis_service import seed_event,get_seats

router = APIRouter(prefix="/events",tags=["Events"])

@router.post("/{event_id}/seed")
async def create_event(event_id:str,total_seats:int=50):
    if total_seats<=0:
        raise HTTPException(
            status_code=400,
            detail="Total seats must be greater than zero"
        )
    await seed_event(event_id,total_seats)
    return{
        "event_id":event_id,
        "available_seats":total_seats
    }


@router.get("/{event_id}/status")
async def get_event_status(event_id:str):
    seats = await get_seats(event_id)
    if seats is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )
    return{
        "event_id":event_id,
        "remaining_seats":seats
    }

