import json
from aiokafka import AIOKafkaProducer
from app.core.config import settings


producer = None

def serialize_data(value):
    return json.dumps(value).encode("utf-8")


async def start_producer():
    global producer
    producer=AIOKafkaProducer(
        bootstrap_servers=settings.kafka_bootstrap_servers,
        value_serializer=serialize_data
    )
    await producer.start()

async def stop_producer():
    global producer
    if producer is not None:
        await producer.stop()
        producer=None


async def publish_booking(payload:dict):
    if producer is None:
        raise RuntimeError("Kafka producer has not started")
    await producer.send_and_wait(settings.kafka_topic,payload)