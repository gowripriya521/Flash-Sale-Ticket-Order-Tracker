from fastapi import FastAPI
from app.routes.events import router as events_router
from app.routes.bookings import router as bookings_router

app=FastAPI(
    title="Flash-Sale Ticket & Order Tracker",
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
