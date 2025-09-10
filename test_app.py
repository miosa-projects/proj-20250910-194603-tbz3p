import pytest
from app import create_app
from models import db, Task


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client


def test_health(client):
    rv = client.get("/health")
    assert rv.status_code == 200
    assert rv.json["status"] == "ok"


def test_create_and_list_task(client):
    rv = client.post("/api/tasks", json={"title": "Test"})
    assert rv.status_code == 201
    assert rv.json["title"] == "Test"
    rv = client.get("/api/tasks")
    assert rv.status_code == 200
    assert len(rv.json) == 1


def test_get_task(client):
    rv = client.post("/api/tasks", json={"title": "Fetch me"})
    tid = rv.json["id"]
    rv = client.get(f"/api/tasks/{tid}")
    assert rv.status_code == 200
    assert rv.json["title"] == "Fetch me"


def test_update_task(client):
    rv = client.post("/api/tasks", json={"title": "Old"})
    tid = rv.json["id"]
    rv = client.put(f"/api/tasks/{tid}", json={"title": "New"})
    assert rv.status_code == 200
    assert rv.json["title"] == "New"


def test_delete_task(client):
    rv = client.post("/api/tasks", json={"title": "To be deleted"})
    tid = rv.json["id"]
    rv = client.delete(f"/api/tasks/{tid}")
    assert rv.status_code == 204
    rv = client.get(f"/api/tasks/{tid}")
    assert rv.status_code == 404