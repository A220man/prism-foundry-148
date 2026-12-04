"""Tests for the ontology graph module."""
import sys
sys.path.insert(0, "/var/lib/alan-portfolio/workspaces/ryan/prism-foundry-148/prism_foundry/backend")

from graph import GraphNode, GraphEdge, Graph


def test_graph_node_creation():
    """Test that a GraphNode can be created with name and type."""
    node = GraphNode(name="Person", node_type="Class")
    assert node.name == "Person"
    assert node.node_type == "Class"
    assert node.to_dict() == {"name": "Person", "type": "Class", "metadata": {}}


def test_graph_node_with_metadata():
    """Test that a GraphNode accepts metadata."""
    node = GraphNode(name="Person", metadata={"key": "value"})
    assert node.metadata == {"key": "value"}
    # Default node_type is "Concept"
    assert node.to_dict() == {"name": "Person", "type": "Concept", "metadata": {"key": "value"}}


def test_graph_edge_creation():
    """Test that a GraphEdge can be created."""
    source = GraphNode(name="Person")
    target = GraphNode(name="Employee")
    edge = GraphEdge(source=source, target=target, relationship="is_employee_of")
    assert edge.source.name == "Person"
    assert edge.target.name == "Employee"
    assert edge.relationship == "is_employee_of"
    assert edge.to_dict() == {
        "source": "Person",
        "target": "Employee",
        "relationship": "is_employee_of",
        "metadata": {},
    }


def test_graph_creation_and_serialization():
    """Test that a Graph can hold nodes and edges and serialize."""
    graph = Graph(name="TestGraph")
    node1 = GraphNode(name="Person", node_type="Class")
    node2 = GraphNode(name="Employee", node_type="Class")
    edge = GraphEdge(source=node1, target=node2, relationship="is_employee_of")

    graph.add_node(node1)
    graph.add_node(node2)
    graph.add_edge(edge)

    assert len(graph.nodes) == 2
    assert len(graph.edges) == 1
    result = graph.to_dict()
    assert result["name"] == "TestGraph"
    assert len(result["nodes"]) == 2
    assert len(result["edges"]) == 1
    assert result["edges"][0]["relationship"] == "is_employee_of"


def test_graph_empty():
    """Test that an empty graph serializes correctly."""
    graph = Graph(name="EmptyGraph")
    result = graph.to_dict()
    assert result["name"] == "EmptyGraph"
    assert result["nodes"] == []
    assert result["edges"] == []
