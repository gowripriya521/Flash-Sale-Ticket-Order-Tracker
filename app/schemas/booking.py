from pydantic import BaseModel

class BookingCreate(BaseModel):
    event_id:str
    buyer_name:str
    seats:int

class BookingAccepted(BaseModel):
    booking_id:str
    event_id:str
    seats:int
    remaining_seats:int
    status:int

class BookingRead(BaseModel):
    booking_id:str
    event_id:str
    buyer_name:str
    seats:int
    status:str
