from datetime import datetime
from pydantic import BaseModel,Field,ConfigDict


class BookingCreate(BaseModel):
    event_id:str
    buyer_name:str
    seats:int=Field(default=1,ge=1)


class BookingAccepted(BaseModel):
    booking_id:str
    event_id:str
    seats:int
    remaining_seats:int
    status:str


class BookingRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:int
    booking_id:str
    event_id:str
    buyer_name:str
    seats:int
    status:str
    created_at:datetime