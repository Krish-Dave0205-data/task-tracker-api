from fastapi.testclient import TestClient
from app import app
from controllers.task_controller import tasks

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_add_task():
    tasks.clear()

    response = client.post("/tasks", json={
        "task_id": 1,
        "title": "Test Task",
        "description": "Testing API",
        "status": "pending"
    })

    assert response.status_code == 200
    assert response.json()["task_id"] == 1


def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200


def test_get_task():
    tasks.clear()

    client.post("/tasks", json={
        "task_id": 1,
        "title": "Test Task",
        "description": "Testing API",
        "status": "pending"
    })

    response = client.get("/tasks/1")
    assert response.status_code == 200


def test_task_not_found():
    response = client.get("/tasks/999")
    assert response.status_code == 404