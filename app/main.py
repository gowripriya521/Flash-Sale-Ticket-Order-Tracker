# from contextlib import asynccontextmanager
# from fastapi import FastAPI

# from app.database.connection import create_db_tables
# from app.routes.events import router as events_router
# from app.routes.bookings import router as bookings_router
# from app.services.kafka_service import start_producer, stop_producer
# from app.services.redis_service import redis_client


# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     create_db_tables()
#     await redis_client.ping()
#     await start_producer()
#     try:
#         yield
#     finally:
#         await stop_producer()
#         await redis_client.aclose()


# app = FastAPI(
#     title="Flash-Sale Ticket & Order Tracker",
#     description="Ticket booking with Redis seat reservation and Kafka background persistence.",
#     version="1.0.0",
#     lifespan=lifespan,
# )

# app.include_router(events_router)
# app.include_router(bookings_router)


# @app.get("/", tags=["Health"])
# def home():
#     return {"message": "Flash-Sale Ticket & Order Tracker is running"}


# @app.get("/health", tags=["Health"])
# async def health():
#     await redis_client.ping()
#     return {"status": "healthy"}

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database.connection import create_db_tables
from app.routes.events import router as events_router
from app.routes.bookings import router as bookings_router
from app.services.kafka_service import start_producer, stop_producer
from app.services.redis_service import redis_client


@asynccontextmanager
async def lifespan(app: FastAPI):

    create_db_tables()
    await redis_client.ping()
    await start_producer()

    yield

    await stop_producer()
    await redis_client.aclose()


app = FastAPI(
    title="Flash-Sale Ticket & Order Tracker",
    lifespan=lifespan
)

app.include_router(events_router)
app.include_router(bookings_router)


@app.get("/")
def home():
    return {"message":"Flash-Sale Ticket Tracker is running"}


@app.get("/health")
async def health():
    await redis_client.ping()
    return {"status": "healthy"}
