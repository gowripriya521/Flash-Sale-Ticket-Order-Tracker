import asyncio
import json

from aiokafka import AIOKafkaConsumer
from sqlmodel import Session, select

from app.core.config import settings
from app.database.connection import engine, create_db_tables
from app.models.booking import Booking


def deserialize_data(value):
    return json.loads(value.decode())


def save_booking(data):
    with Session(engine) as session:

        booking = session.exec(
            select(Booking).where(
                Booking.booking_id == data["booking_id"]
            )
        ).first()

        if booking:
            print("Booking already exists")
            return

        booking = Booking(
            booking_id=data["booking_id"],
            event_id=data["event_id"],
            buyer_name=data["buyer_name"],
            seats=data["seats"]
        )

        session.add(booking)
        session.commit()

        print("Booking saved successfully")


async def consume():

    create_db_tables()

    consumer = AIOKafkaConsumer(
        settings.kafka_topic,
        bootstrap_servers=settings.kafka_bootstrap_servers,
        group_id=settings.kafka_group_id,
        auto_offset_reset="earliest",
        enable_auto_commit=False,
        value_deserializer=deserialize_data
    )

    # IMPORTANT: Start the Kafka consumer
    await consumer.start()

    print("Kafka consumer started successfully!")

    try:
        async for message in consumer:

            print("Received message:", message.value)

            save_booking(message.value)

            await consumer.commit()

            print("Message committed successfully!")

    finally:
        await consumer.stop()
        print("Kafka consumer stopped")


if __name__ == "__main__":
    asyncio.run(consume())
