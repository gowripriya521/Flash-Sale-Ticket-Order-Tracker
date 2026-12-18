import uuid
import pytest
from fastapi.testclient import TestClient
import app.main as main
import app.routes.bookings as bookings_route


@pytest.fixture
def client(monkeypatch):

    # Disable Kafka connection during API tests
    async def mock_start():
        pass

    async def mock_stop():
        pass

    async def mock_send_booking(booking_data):
        pass

    monkeypatch.setattr(main, "start_producer", mock_start)
    monkeypatch.setattr(main, "stop_producer", mock_stop)

    # Mock Kafka message publishing
    monkeypatch.setattr(
        bookings_route,
        "send_booking_event",
        mock_send_booking
    )

    with TestClient(main.app) as test_client:
        yield test_client


@pytest.fixture
def event_id():

    return f"test-booking-{uuid.uuid4().hex}"


def test_successful_booking(client, event_id):

    # Create event with 100 seats
    client.post(
        f"/events/{event_id}/seed",
        params={"total_seats": 100}
    )

    # Book 2 seats
    response = client.post(
        "/bookings/",
        json={
            "event_id": event_id,
            "buyer_name": "Priya",
            "seats": 2
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["event_id"] == event_id
    assert data["buyer_name"] == "Priya"
    assert data["seats"] == 2
    assert data["remaining_seats"] == 98
    assert data["status"] == "CONFIRMED"
    assert "booking_id" in data

    # Verify Redis seat count
    status = client.get(
        f"/events/{event_id}/status"
    )

    assert status.json()["remaining_seats"] == 98


def test_booking_with_insufficient_seats(client, event_id):

    # Create event with 5 seats
    client.post(
        f"/events/{event_id}/seed",
        params={"total_seats": 5}
    )

    # Try to book 10 seats
    response = client.post(
        "/bookings/",
        json={
            "event_id": event_id,
            "buyer_name": "Ravi",
            "seats": 10
        }
    )

    assert response.status_code == 400

    assert response.json()["detail"] == (
        "Not enough seats available"
    )

    # Seats should remain unchanged
    status = client.get(
        f"/events/{event_id}/status"
    )

    assert status.json()["remaining_seats"] == 5


def test_booking_for_unknown_event(client):

    response = client.post(
        "/bookings/",
        json={
            "event_id": "unknown-test-event",
            "buyer_name": "Priya",
            "seats": 2
        }
    )

    assert response.status_code == 404

    assert response.json()["detail"] == "Event not found"


def test_booking_with_invalid_seats(client, event_id):

    client.post(
        f"/events/{event_id}/seed",
        params={"total_seats": 10}
    )

    response = client.post(
        "/bookings/",
        json={
            "event_id": event_id,
            "buyer_name": "Priya",
            "seats": -2
        }
    )

    # Pydantic rejects negative seat counts
    assert response.status_code == 422
