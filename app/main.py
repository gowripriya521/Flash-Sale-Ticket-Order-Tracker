from fastapi import FastAPI
from app.routes.events import router as events_router
from app.routes.bookings import router as bookings_router
from contextlib import asynccontextmanager
from app.services.kafka_producer import start_producer,stop_producer

@asynccontextmanager
async def lifespan(app:FastAPI):
    await start_producer()
    yield
    await stop_producer()
app=FastAPI(
    title="Flash-Sale Ticket & Order Tracker",
    lifespan=lifespan
)

app.include_router(events_router)
app.include_router(bookings_router)

@app.get("/")
def home():
    return {
        "message":"Welcome to Flash-Sale Ticket Tracker",
        "status":"Running"
    }


@app.get("/health")
def health_check():
    return {
        "status":"healthy"
    }
