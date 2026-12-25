"""Tests for the API endpoints."""
import sys
sys.path.insert(0, "/var/lib/alan-portfolio/workspaces/ryan/prism-foundry-148/prism_foundry/backend")

from fastapi.testclient import TestClient
from main import app


def test_root_endpoint():
    """Test that the root endpoint returns expected response."""
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data == {"message": "Prism Foundry API", "version": "0.1.0"}


def test_health_endpoint():
    """Test that the health endpoint returns healthy status."""
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data == {"status": "healthy"}


def test_graph_endpoint():
    """Test the /api/graph endpoint."""
    client = TestClient(app)
    response = client.get("/api/graph")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "SampleOntology"
    assert len(data["nodes"]) == 3
    assert len(data["edges"]) == 2
    assert data["edges"][0]["relationship"] == "is_employee_of"


def test_graph_stats_endpoint():
    """Test the /api/graph/stats endpoint returns expected statistics."""
    client = TestClient(app)
    response = client.get("/api/graph/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "SampleOntology"
    assert data["node_count"] == 3
    assert data["edge_count"] == 2
    assert "Class" in data["node_types"]
    assert data["node_types"]["Class"] == 2
    assert "edge_types" in data
    assert data["edge_types"]["is_employee_of"] == 1
    assert data["edge_types"]["has_role"] == 1


def test_graph_nodes_endpoint():
    """Test the /api/graph/nodes endpoint returns expected nodes."""
    client = TestClient(app)
    response = client.get("/api/graph/nodes")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "SampleOntology"
    assert len(data["nodes"]) == 3
    assert data["nodes"][0]["name"] == "Person"
    assert data["nodes"][0]["type"] == "Class"
    assert data["nodes"][1]["name"] == "Employee"
    assert data["nodes"][1]["type"] == "Class"
    assert data["nodes"][2]["name"] == "works_at"
    assert data["nodes"][2]["type"] == "Relationship"
