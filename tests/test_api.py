import pytest
from fastapi.testclient import TestClient

from src.api import app

client = TestClient(app)


def test_healthcheck():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_analyze_document_api_happy_path():
    response = client.post(
        "/analyze",
        json={"text": "AI helps engineers. Engineers build AI."},
    )

    assert response.status_code == 200
    assert response.json() == {
        "total_lines": 1,
        "total_words": 6,
        "unique_words": 4,
        "top_words": {"ai": 2, "engineers": 2, "helps": 1, "build": 1},
    }


def test_analyze_document_api_empty_text():
    response = client.post("/analyze", json={"text": ""})

    assert response.status_code == 200
    assert response.json() == {
        "total_lines": 0,
        "total_words": 0,
        "unique_words": 0,
        "top_words": {},
    }


def test_analyze_document_api_whitespace():
    response = client.post("/analyze", json={"text": "    "})

    assert response.status_code == 200
    assert response.json() == {
        "total_lines": 1,
        "total_words": 0,
        "unique_words": 0,
        "top_words": {},
    }


def test_analyze_document_api_multiline():
    response = client.post(
        "/analyze",
        json={"text": "Hello\nWorld"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "total_lines": 2,
        "total_words": 2,
        "unique_words": 2,
        "top_words": {"hello": 1, "world": 1},
    }


def test_analyze_document_api_invalid_method():
    response = client.get("/analyze")

    assert response.status_code == 405
    assert response.json()["detail"] == "Method Not Allowed"


def test_analyze_document_api_invalid_endpoint():
    response = client.post(
        "/unknown",
        json={"text": "Hello world"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Not Found"


@pytest.mark.parametrize(
    "invalid_input",
    [{}, {"text": 123}, {"text": None}],
    ids=["missing_field", "invalid_type", "null_text"],
)
def test_analyze_document_invalid_input(invalid_input):
    response = client.post("/analyze", json=invalid_input)

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "text"]
