from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_prediction():
    response = client.post("/predict", json={"text": "great experience"})
    assert response.status_code == 200
    assert response.json()["sentiment"] == "Positive"
