"""Tests for the POST /users endpoint."""

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

VALID_USER = {
    "first_name": "Jan",
    "last_name": "Kowalski",
    "email": "jan.kowalski@example.com",
    "phone": "123456789",
}


def test_create_user_with_valid_data():
    """Valid data returns 201 and echoes the user back."""
    response = client.post("/users", json=VALID_USER)

    assert response.status_code == 201
    assert response.json()["message"] == "User created successfully."
    assert response.json()["user"] == VALID_USER


def test_create_user_with_invalid_email():
    """An invalid e-mail returns 422."""
    response = client.post("/users", json={**VALID_USER, "email": "not-an-email"})

    assert response.status_code == 422


def test_create_user_with_too_short_phone():
    """A phone number shorter than 9 digits returns 422."""
    response = client.post("/users", json={**VALID_USER, "phone": "12345"})

    assert response.status_code == 422


def test_create_user_with_too_short_first_name():
    """A first name shorter than 2 characters returns 422."""
    response = client.post("/users", json={**VALID_USER, "first_name": "J"})

    assert response.status_code == 422