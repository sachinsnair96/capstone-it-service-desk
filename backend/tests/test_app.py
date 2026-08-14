import os
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import create_app, db

def setup_app():
    app = create_app()
    app.config["TESTING"] = True
    return app

def test_health():
    app = setup_app()
    client = app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_create_and_list_ticket():
    app = setup_app()
    client = app.test_client()

    response = client.post("/api/tickets", json={
        "title": "VPN connectivity issue",
        "description": "User cannot connect to office VPN",
        "priority": "High"
    })

    assert response.status_code == 201
    assert response.json["priority"] == "High"

    response = client.get("/api/tickets")
    assert response.status_code == 200
    assert len(response.json) == 1

def test_ticket_requires_title():
    app = setup_app()
    client = app.test_client()

    response = client.post("/api/tickets", json={
        "description": "Missing title"
    })

    assert response.status_code == 400
