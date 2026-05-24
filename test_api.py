from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_reports_default_page():
    response = client.get("/reports")
    assert response.status_code == 200

    body = response.json()
    assert body["total"] == 120
    assert body["offset"] == 0
    assert body["limit"] == 20
    assert len(body["items"]) == 20
    assert body["items"][0]["id"] == 120


def test_reports_with_filters():
    response = client.get(
        "/reports",
        params={
            "status": "approved",
            "sort": "id",
            "descending": "false",
            "offset": 0,
            "limit": 5,
        },
    )
    assert response.status_code == 200

    body = response.json()
    assert body["limit"] == 5
    assert len(body["items"]) <= 5

    for row in body["items"]:
        assert row["status"] == "approved"

