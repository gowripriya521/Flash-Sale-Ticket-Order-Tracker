
import asyncio

from app.services.kafka_producer import (
    start_producer,
    send_booking_event,
    stop_producer
)


async def main():

    try:
        # Connect to Kafka
        await start_producer()

        # Sample booking information
        booking_data = {
            "booking_id": "booking-101",
            "event_id": "concert-1",
            "buyer_name": "Priya",
            "seats": 2,
            "status": "CONFIRMED"
        }

        # Send booking event
        await send_booking_event(booking_data)

    finally:
        # Close Kafka connection
        await stop_producer()


asyncio.run(main())
