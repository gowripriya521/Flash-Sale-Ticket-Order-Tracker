from datetime import datetime,timezone
from sqlmodel import SQLModel,Field


def current_time():
    return datetime.now(timezone.utc)

class Booking(SQLModel,table=True):
    id:int | None=Field(default=None,primary_key=True)
    booking_id:str=Field(unique=True)
    event_id:str
    buyer_name:str
    seats:int
    status:str="CONFIRMED"
    created_at:datetime=Field(default_factory=current_time) 