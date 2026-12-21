import asyncio
import json
from aiokafka import AIOKafkaConsumer
from sqlmodel import Session
from app.core.config import settings
from app.database.connection import engine
from app.models.booking import Booking


def deserialize_data(value):
    return json.loads(value.decode())


def save_booking(data):
    with Session(engine) as session:
        booking=Booking(
            booking_id=data["booking_id"],
            event_id=data["event_id"],
            buyer_name=data["buyer_name"],
            seats=data["seats"],
            status="CONFIRMED"
        )
        session.add(booking)
        session.commit()
        print("Booking saved!")

async def consume():
    consumer=AIOKafkaConsumer(
        settings.kafka_topic,
        bootstrap_servers=settings.kafka_bootstrap_servers,
        group_id=settings.kafka_group_id,
        value_deserializer=deserialize_data
    )
    await consumer.start()
    try:
        async for message in consumer:
            save_booking(message.value)
            await consumer.commit()
    finally:
        await consumer.stop()

if __name__ == "__main__":
    asyncio.run(consume())