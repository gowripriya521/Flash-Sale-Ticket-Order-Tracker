from pydantic import BaseModel, Field


class EventCreate(BaseModel):
    event_id:str
    total_seats:int=Field(default=50,gt=0)