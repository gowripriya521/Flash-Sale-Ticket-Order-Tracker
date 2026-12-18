import json
from aiokafka import AIOKafkaProducer

KAFKA_SERVER="localhost:9092"
TOPIC_NAME="booking.created"

producer=None


async def start_producer():
    global producer
    producer=AIOKafkaProducer(
        bootstrap_servers=KAFKA_SERVER
    )
    await producer.start()
    print("Kafka Producer connected successfully!")


async def send_booking_event(booking_data):
    if producer is None:
        raise RuntimeError("Kafka producer is not running")

    message=json.dumps(booking_data).encode("utf-8")

    await producer.send_and_wait(
        TOPIC_NAME,
        message
    )

    print("Booking event sent to Kafka!")


async def stop_producer():
    global producer
    if producer is not None:
        await producer.stop()
        producer=None
        print("Kafka Producer stopped!")
