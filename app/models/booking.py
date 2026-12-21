from datetime import datetime,timezone
from sqlmodel import SQLModel,Field

def get_current_time():
    return datetime.now(timezone.utc)

class Booking(SQLModel,table=True):
    id: int|None=Field(default=None,primary_key=True)
    booking_id:str=Field(unique=True,index=True)
    event_id:str=Field(unique=True)
    buyer_name:str
    seats:int=Field(gt=0)
    status:str="CONFIRMED"
    created_at:datetime=Field(default_factory=get_current_time)