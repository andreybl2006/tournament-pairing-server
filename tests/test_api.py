from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_pairings_valid():
    # Отправляем запрос с футбольными командами
    r = client.post("/pairings", json={"participants": ["Спартак", "Зенит", "Динамо", "ЦСКА"]})
    assert r.status_code == 200
    assert r.json()["total_rounds"] == 3

def test_empty_returns_422():
    r = client.post("/pairings", json={"participants": []})
    assert r.status_code == 422

def test_duplicates_returns_400():
    # Две одинаковые команды — ошибка
    r = client.post("/pairings", json={"participants": ["Спартак", "Спартак", "Зенит"]})
    assert r.status_code == 400