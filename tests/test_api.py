import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_retorna_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_recarga_valida_retorna_resultado():
    response = client.post("/recarga", json={"monto": 10000, "premium": False})
    assert response.status_code == 200
    data = response.json()
    assert data["bonificacion_datos"] == 10.0
    assert data["premium"] is False


def test_recarga_premium_retorna_bonificacion_adicional():
    response = client.post("/recarga", json={"monto": 30000, "premium": True})
    assert response.status_code == 200
    assert response.json()["bonificacion_datos"] == 30.0


def test_recarga_monto_invalido_retorna_422():
    response = client.post("/recarga", json={"monto": 999, "premium": False})
    assert response.status_code == 422


def test_recarga_monto_maximo_invalido_retorna_422():
    response = client.post("/recarga", json={"monto": 50001, "premium": False})
    assert response.status_code == 422
