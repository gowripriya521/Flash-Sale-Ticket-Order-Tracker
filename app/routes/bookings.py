from fastapi import APIRouter,HTTPException
import uuid
from app.schemas.booking import BookingRequest
from app.services.redis_service import book_seats
from app.services.kafka_producer import send_booking_event

router=APIRouter(prefix="/bookings",tags=["Bookings"])

bookings={}


@router.post("/")
async def create_booking(request:BookingRequest):
    result=await book_seats(
        request.event_id,
        request.seats
    )
    if result=="Event not found":
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )
    if result=="Not enough seats":
        raise HTTPException(
            status_code=400,
            detail="Not enough seats available"
        )
    if result=="Invalid seat count":
        raise HTTPException(
            status_code=400,
            detail="Invalid seat count"
        )
    booking_id=str(uuid.uuid4())
    booking_data={
        "booking_id":booking_id,
        "event_id":request.event_id,
        "buyer_name":request.buyer_name,
        "seats":request.seats,
        "remaining_seats":result,
        "status":"CONFIRMED"
    }
    # await send_booking_event(booking_data)
    bookings[booking_id]=booking_data
    await send_booking_event(booking_data)
    return booking_data
