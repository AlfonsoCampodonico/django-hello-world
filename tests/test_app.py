"""End-to-end tests using DRF's APIClient.

No database is touched — the greeting store is in-memory — so these run fast
and need no migrations.
"""

from rest_framework import status
from rest_framework.test import APIClient

client = APIClient()


def test_root():
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Hello from Laravel Cloud"}


def test_health():
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "ok"}


def test_list_greetings_seeded():
    response = client.get("/api/v1/greetings")
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert len(body) >= 2
    assert all("id" in g and "text" in g for g in body)


def test_create_and_fetch_greeting():
    created = client.post("/api/v1/greetings", {"text": "Hi there"}, format="json")
    assert created.status_code == status.HTTP_201_CREATED
    greeting = created.json()
    assert greeting["text"] == "Hi there"

    fetched = client.get(f"/api/v1/greetings/{greeting['id']}")
    assert fetched.status_code == status.HTTP_200_OK
    assert fetched.json() == greeting


def test_get_missing_greeting_returns_404():
    response = client.get("/api/v1/greetings/999999")
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_openapi_schema_is_served():
    response = client.get("/api/schema/")
    assert response.status_code == status.HTTP_200_OK


def test_create_greeting_rejects_missing_text():
    response = client.post("/api/v1/greetings", {}, format="json")
    assert response.status_code == status.HTTP_400_BAD_REQUEST
