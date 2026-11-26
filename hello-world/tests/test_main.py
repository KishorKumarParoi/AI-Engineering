import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_hello_world_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "Hello, World" in data["message"]
    assert "hostname" in data
    assert "timestamp" in data
    assert "environment" in data
    assert "X-Response-Time" in response.headers


def test_liveness_probe_healthz():
    response = client.get("/healthz")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["checks"]["process"] == "alive"


def test_readiness_probe_readyz():
    response = client.get("/readyz")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ready"
    assert data["checks"]["model_weights_loaded"] is True


def test_prometheus_metrics_endpoint():
    # Make a request to generate metrics
    client.get("/")
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"http_requests_total" in response.content
    assert b"http_request_duration_seconds" in response.content
