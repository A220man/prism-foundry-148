from __future__ import annotations

from typing import Any, Dict, List, Optional


class GraphNode:
    """A node in the ontology graph."""

    def __init__(self, name: str, node_type: str = "Concept", metadata: Optional[Dict[str, Any]] = None):
        self.name = name
        self.node_type = node_type
        self.metadata = metadata if metadata is not None else {}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "type": self.node_type,
            "metadata": self.metadata,
        }


class GraphEdge:
    """An edge connecting two nodes in the ontology graph."""

    def __init__(
        self,
        source: GraphNode,
        target: GraphNode,
        relationship: str = "related_to",
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.source = source
        self.target = target
        self.relationship = relationship
        self.metadata = metadata if metadata is not None else {}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "source": self.source.name,
            "target": self.target.name,
            "relationship": self.relationship,
            "metadata": self.metadata,
        }


class Graph:
    """A collection of nodes and edges representing an ontology graph."""

    def __init__(self, name: str = "OntologyGraph"):
        self.name = name
        self.nodes: List[GraphNode] = []
        self.edges: List[GraphEdge] = []

    def add_node(self, node: GraphNode) -> None:
        self.nodes.append(node)

    def add_edge(self, edge: GraphEdge) -> None:
        self.edges.append(edge)

    def find_node_by_name(self, name: str) -> Optional[GraphNode]:
        """Find a node by its name, returning None if not found."""
        for node in self.nodes:
            if node.name == name:
                return node
        return None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "nodes": [node.to_dict() for node in self.nodes],
            "edges": [edge.to_dict() for edge in self.edges],
        }
