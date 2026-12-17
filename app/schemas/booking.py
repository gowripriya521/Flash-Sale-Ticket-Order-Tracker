from pydantic import BaseModel,Field

class BookingRequest(BaseModel):
    event_id:str
    buyer_name:str
    seats: int = Field(default=1, gt=0)

