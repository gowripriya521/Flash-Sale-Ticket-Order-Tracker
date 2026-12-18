from sqlmodel import SQLModel,Field
from typing import Optional
from datetime import datetime


class Booking(SQLModel,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    booking_id:str=Field(index=True,unique=True,max_length=50)
    event_id:str=Field(max_length=50)   
    buyer_name:str=Field(max_length=100)
    seats:int
    status:str=Field(default="CONFIRMED",max_length=30)
    created_at:Optional[datetime]=Field(default=None)