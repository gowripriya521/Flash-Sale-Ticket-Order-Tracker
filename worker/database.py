from sqlmodel import Session,select
from app.database.connection import engine
from app.database.models import Booking


# Save booking information
def save_booking(booking_data):

    with Session(engine) as session:

        # Check whether booking already exists
        statement = select(Booking).where(
            Booking.booking_id == booking_data["booking_id"]
        )

        existing_booking = session.exec(statement).first()

        if existing_booking:
            print("Booking already exists!")
            return

        # Create a new booking
        new_booking = Booking(
            booking_id=booking_data["booking_id"],
            event_id=booking_data["event_id"],
            buyer_name=booking_data["buyer_name"],
            seats=booking_data["seats"],
            status=booking_data["status"]
        )

        # Save booking in PostgreSQL
        session.add(new_booking)
        session.commit()

        print("Booking saved to PostgreSQL!")
