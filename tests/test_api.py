import json

import pytest
from django.test import Client


@pytest.mark.django_db
def test_list_empty():
    client = Client()
    r = client.get("/api/tasks/")
    assert r.status_code == 200
    assert r.json() == []


@pytest.mark.django_db
def test_crud_flow():
    client = Client()

    payload = {
        "title": "Write tests",
        "description": "Add pytest coverage for the API",
        "due_date": "2025-12-31",
        "status": "pending",
    }

    r = client.post("/api/tasks/", data=json.dumps(payload), content_type="application/json")
    assert r.status_code == 201, r.content
    data = r.json()
    assert data["id"] > 0
    task_id = data["id"]

    r = client.get(f"/api/tasks/{task_id}/")
    assert r.status_code == 200
    assert r.json()["id"] == task_id

    r = client.put(
        f"/api/tasks/{task_id}/",
        data=json.dumps({"status": "done"}),
        content_type="application/json",
    )
    assert r.status_code == 200
    assert r.json()["status"] == "done"

    r = client.delete(f"/api/tasks/{task_id}/")
    assert r.status_code == 204

    r = client.get(f"/api/tasks/{task_id}/")
    assert r.status_code == 404


@pytest.mark.django_db
def test_validation_error():
    client = Client()
    r = client.post(
        "/api/tasks/",
        data=json.dumps({"title": "x", "status": "invalid"}),
        content_type="application/json",
    )
    assert r.status_code == 400
