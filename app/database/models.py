from sqlmodel import SQLModel,Field
from typing import Optional
from datetime import datetime
from app.models.booking import Booking

class Booking(SQLModel,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    booking_id:str=Field(index=True,unique=True,)
    event_id:str=Field(index=True)  
    buyer_name:str
    seats:int
    remaining_seats: int
    status:str="CONFIRMED"
