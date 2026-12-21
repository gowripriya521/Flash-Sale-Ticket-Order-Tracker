from uuid import uuid4
from fastapi import APIRouter,HTTPException,status
from sqlmodel import Session,Depends,select
from app.database.connection import get_session
from app.models.booking import Booking
from app.schemas.booking import BookingCreate,BookingAccepted,BookingRead
from app.services.redis_service import reserve_seats,refund_seats
from app.services.kafka_service import publish_booking

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("",response_model=BookingAccepted,status_code=202)
async def create_booking(request:BookingCreate):
    remaining=await reserve_seats(request.event_id,request.seats)
    if remaining==-1:
        raise HTTPException(404,"Event not found")

    if remaining==-2:
        raise HTTPException(409,"Not enough seats")
    booking_id=str(uuid4())
    message={
        "booking_id":booking_id,
        "event_id":request.event_id,
        "buyer_name":request.buyer_name,
        "seats":request.seats,
    }
    try:
        await publish_booking(message)
    except Exception:
        await refund_seats(request.event_id,request.seats)
        raise HTTPException(503,"Booking could not be queued")
    return BookingAccepted(
        booking_id=booking_id,
        event_id=request.event_id,
        seats=request.seats,
        status=remaining
    )


@router.get("/{booking_id}",response_model=BookingRead)
def get_booking(booking_id:str,session:Session=Depends(get_session)):
    booking=session.exec(
        select(Booking).where(Booking.booking_id==booking_id)
    ).first()
    if booking is None:
        raise HTTPException(status_code=404,detail="Booking not found")
    return booking
