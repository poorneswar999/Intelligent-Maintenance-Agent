from unittest.mock import patch

import mysql.connector
import pytest

import classifier
import database
from app import create_app
from models import Classification

ROW = {"id": 1, "complaint": "Motor wiring is damaged.", "category": "Electrical",
       "priority": "High", "explanation": "e", "status": "Open",
       "created_at": "2026-01-01T00:00:00+00:00"}
RESULT = Classification(category="Electrical", priority="High", explanation="e")
BODY = {"complaint": ROW["complaint"]}


@pytest.fixture
def client():
    return create_app().test_client()


def test_create(client):
    with patch("classifier.classify", return_value=RESULT), \
         patch("database.insert_complaint", return_value=dict(ROW)) as insert:
        response = client.post("/api/complaints", json=BODY)
    assert response.status_code == 201
    assert response.json["requires_inspection"] is True
    insert.assert_called_once()


@pytest.mark.parametrize("kwargs", [{"json": {"complaint": ""}}, {"json": {"complaint": 5}},
                                    {"json": []}, {"data": "nonsense"}])
def test_invalid_input(client, kwargs):
    assert client.post("/api/complaints", **kwargs).status_code == 400


@pytest.mark.parametrize("exc,code", [(classifier.AIServiceError("secret"), 503),
                                      (classifier.InvalidAIResponse("secret"), 502)])
def test_ai_errors_save_nothing(client, exc, code):
    with patch("classifier.classify", side_effect=exc), \
         patch("database.insert_complaint") as insert:
        response = client.post("/api/complaints", json=BODY)
    assert response.status_code == code
    assert "secret" not in response.text
    insert.assert_not_called()


@pytest.mark.parametrize("url", ["/api/complaints", "/api/complaints/1", "/api/health"])
def test_database_down(client, url):
    with patch("mysql.connector.connect",
               side_effect=mysql.connector.Error("secret")):
        response = client.get(url)
    assert response.status_code == 503
    assert "secret" not in response.text


def test_reads(client):
    with patch("database.get_complaints", return_value=[dict(ROW)]):
        assert client.get("/api/complaints").json[0]["id"] == 1
    with patch("database.get_complaint", return_value=None):
        assert client.get("/api/complaints/9").status_code == 404
