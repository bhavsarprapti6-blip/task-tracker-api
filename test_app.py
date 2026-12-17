
from fastapi.testclient import TestClient
from main import app, tasks

client = TestClient(app)


def setup_function():
    tasks.clear()


def test_add_task():
    response = client.post("/tasks", json={
        "task_id": 1,
        "title": "Complete assignment",
        "status": "pending"
    })

    assert response.status_code == 200
    assert response.json()["message"] == "Task added successfully"


def test_get_tasks():
    client.post("/tasks", json={
        "task_id": 1,
        "title": "Learn Jenkins",
        "status": "pending"
    })

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_task_by_id():
    client.post("/tasks", json={
        "task_id": 1,
        "title": "Learn FastAPI",
        "status": "pending"
    })

    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json()["title"] == "Learn FastAPI"


def test_update_task_status():
    client.post("/tasks", json={
        "task_id": 1,
        "title": "Complete Jenkins",
        "status": "pending"
    })

    response = client.patch(
        "/tasks/1/status?status=completed"
    )

    assert response.status_code == 200
    assert response.json()["task"]["status"] == "completed"


def test_task_not_found():
    response = client.get("/tasks/999")

    assert response.status_code == 404
