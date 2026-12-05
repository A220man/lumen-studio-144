"""Tests for lumen-studio-144 basic API endpoints."""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    """GET /api/health returns status ok and version."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data == {"status": "ok", "version": "0.1.0"}


def test_info_endpoint():
    """GET /api/info returns product name and description."""
    response = client.get("/api/info")
    assert response.status_code == 200
    data = response.json()
    assert data == {"name": "lumen-studio-144", "description": "AI/ML developer tools"}
