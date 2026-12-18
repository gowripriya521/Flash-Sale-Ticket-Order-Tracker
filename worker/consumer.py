# import asyncio
# import json
# from aiokafka import AIOKafkaConsumer

# KAFKA_SERVER="localhost:9092"
# TOPIC_NAME="booking.created"


# async def consume_booking():
#     consumer = AIOKafkaConsumer(
#         TOPIC_NAME,
#         bootstrap_servers=KAFKA_SERVER,
#         group_id="booking-consumers",
#         auto_offset_reset="earliest"
#     )
#     await consumer.start()
#     print("Kafka Consumer started!")
#     print("Waiting for booking messages...")
#     try:
#         async for message in consumer:
#             booking_data=json.loads(
#                 message.value.decode("utf-8")
#             )
#             print("\nNew Booking Received!")
#             print(booking_data)
#     finally:
#         await consumer.stop()
#         print("Kafka Consumer stopped!")

# if __name__ == "__main__":
#     asyncio.run(consume_booking())


import asyncio
import json

from aiokafka import AIOKafkaConsumer
from worker.database import save_booking

KAFKA_SERVER = "localhost:9092"
TOPIC_NAME = "booking.created"


async def consume_booking():

    consumer = AIOKafkaConsumer(
        TOPIC_NAME,
        bootstrap_servers=KAFKA_SERVER,
        group_id="booking-consumers",
        auto_offset_reset="earliest"
    )

    await consumer.start()

    print("Kafka Consumer started!")
    print("Waiting for booking messages...")

    try:
        async for message in consumer:

            booking_data = json.loads(
                message.value.decode("utf-8")
            )

            print("\nNew Booking Received!")
            print(booking_data)

            try:
                save_booking(booking_data)
                print("Database operation completed!")

            except Exception as error:
                print("Database saving failed!")
                print(error)

    finally:
        await consumer.stop()
        print("Kafka Consumer stopped!")


if __name__ == "__main__":
    try:
        asyncio.run(consume_booking())
    except KeyboardInterrupt:
        print("Consumer stopped by user.")

