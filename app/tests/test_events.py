import uuid
import pytest
from fastapi.testclient import TestClient
import app.main as main
from app.services.redis_service import r


@pytest.fixture
def client(monkeypatch):

    # Disable Kafka connection during API tests
    async def mock_start():
        pass

    async def mock_stop():
        pass

    monkeypatch.setattr(main, "start_producer", mock_start)
    monkeypatch.setattr(main, "stop_producer", mock_stop)

    with TestClient(main.app) as test_client:
        yield test_client


@pytest.fixture
def event_id():

    return f"test-event-{uuid.uuid4().hex}"


def test_create_event(client, event_id):

    response = client.post(
        f"/events/{event_id}/seed",
        params={"total_seats": 100}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["event_id"] == event_id
    assert data["available_seats"] == 100


def test_get_event_status(client, event_id):

    # Create event first
    client.post(
        f"/events/{event_id}/seed",
        params={"total_seats": 100}
    )

    response = client.get(
        f"/events/{event_id}/status"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["event_id"] == event_id
    assert data["remaining_seats"] == 100


def test_create_event_with_invalid_seats(client, event_id):

    response = client.post(
        f"/events/{event_id}/seed",
        params={"total_seats": 0}
    )

    assert response.status_code == 400


def test_get_unknown_event(client):

    response = client.get(
        "/events/unknown-test-event/status"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Event not found"
