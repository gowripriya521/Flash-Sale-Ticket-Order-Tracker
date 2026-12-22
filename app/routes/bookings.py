from uuid import uuid4
from fastapi import APIRouter,Depends,HTTPException
from sqlmodel import Session,select
from app.database.connection import get_session
from app.models.booking import Booking
from app.schemas.booking import BookingCreate,BookingAccepted,BookingRead
from app.services.redis_service import reserve_seats,refund_seats,redis_client
from app.services.kafka_service import publish_booking


router=APIRouter(prefix="/bookings",tags=["Bookings"])

@router.post("",response_model=BookingAccepted,status_code=202)
async def create_booking(
    request:BookingCreate,
    session:Session=Depends(get_session)
):
    existing=session.exec(select(Booking).where(Booking.event_id==request.event_id)
    ).first()
    if existing:
        raise HTTPException(
            status_code=409,
            detail="This event has already been booked."
        )
    duplicate_key=f"booked_event:{request.event_id}"
    is_new = await redis_client.set(duplicate_key,"1",nx=True)
    if not is_new:
        raise HTTPException(
            status_code=409,
            detail="This event has already been booked."
        )
    remaining=await reserve_seats(
        request.event_id,
        request.seats
    )
    if remaining==-1:
        await redis_client.delete(duplicate_key)
        raise HTTPException(404,"Event not found")

    if remaining==-2:
        await redis_client.delete(duplicate_key)
        raise HTTPException(409,"Not enough seats")
    booking_id = str(uuid4())
    data = {
        "booking_id":booking_id,
        "event_id":request.event_id,
        "buyer_name":request.buyer_name,
        "seats":request.seats,
        "remaining_seats":remaining
    }
    try:
        await publish_booking(data)
    except Exception:
        await refund_seats(request.event_id,request.seats)
        await redis_client.delete(duplicate_key)
        raise HTTPException(
            status_code=503,
            detail="Booking could not be queued"
        )
    return BookingAccepted(
        booking_id=booking_id,
        event_id=request.event_id,
        seats=request.seats,
        remaining_seats=remaining,
        status="QUEUED"
    )

@router.get("/{booking_id}",response_model=BookingRead)
def get_booking(
    booking_id:str,
    session:Session=Depends(get_session)
):
    booking=session.exec(
        select(Booking).where(Booking.booking_id==booking_id)
    ).first()

    if booking is None:
        raise HTTPException(404,"Booking not found")
    return booking
