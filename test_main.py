from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_parent():
    response = client.post("/api/v1/parents/?name=Test&email=test@mail.com")
    assert response.status_code == 200

def test_create_lsa():
    response = client.post("/api/v1/lsas/?name=TestLSA&skills=math")
    assert response.status_code == 200

def test_search_lsa():
    response = client.get("/api/v1/lsas/search/?skill=math")
    assert response.status_code == 200

def test_get_bookings():
    response = client.get("/api/v1/bookings/")
    assert response.status_code == 200