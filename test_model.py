from app.database.models import Booking

booking = Booking(
    booking_id="BOOK001",
    event_id="EVENT001",
    buyer_name="Priya",
    seats=2
)

print(booking)
print("Booking ID:", booking.booking_id)
print("Buyer:", booking.buyer_name)