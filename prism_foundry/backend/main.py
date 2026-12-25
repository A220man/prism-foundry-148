from fastapi import FastAPI

app = FastAPI(
    title="Prism Foundry",
    description="Auto Ontology: Python framework for building semantic, graph-based reasoning layers over data",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {"message": "Prism Foundry API", "version": "0.1.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/api/graph")
async def get_sample_graph():
    """Return a sample ontology graph."""
    from prism_foundry.backend.graph import GraphNode, GraphEdge, Graph

    graph = Graph(name="SampleOntology")

    node1 = GraphNode(name="Person", node_type="Class")
    node2 = GraphNode(name="Employee", node_type="Class")
    node3 = GraphNode(name="works_at", node_type="Relationship")

    graph.add_node(node1)
    graph.add_node(node2)
    graph.add_node(node3)

    edge1 = GraphEdge(source=node1, target=node2, relationship="is_employee_of")
    edge2 = GraphEdge(source=node1, target=node3, relationship="has_role")

    graph.add_edge(edge1)
    graph.add_edge(edge2)

    return graph.to_dict()


@app.get("/api/graph/stats")
async def graph_stats():
    """Return statistics about the sample ontology graph."""
    from prism_foundry.backend.graph import GraphNode, GraphEdge, Graph

    graph = Graph(name="SampleOntology")

    node1 = GraphNode(name="Person", node_type="Class")
    node2 = GraphNode(name="Employee", node_type="Class")
    node3 = GraphNode(name="works_at", node_type="Relationship")

    graph.add_node(node1)
    graph.add_node(node2)
    graph.add_node(node3)

    edge1 = GraphEdge(source=node1, target=node2, relationship="is_employee_of")
    edge2 = GraphEdge(source=node1, target=node3, relationship="has_role")

    graph.add_edge(edge1)
    graph.add_edge(edge2)

    node_types = {}
    for node in graph.nodes:
        nt = node.node_type
        node_types[nt] = node_types.get(nt, 0) + 1

    edge_types = {}
    for edge in graph.edges:
        rt = edge.relationship
        edge_types[rt] = edge_types.get(rt, 0) + 1

    return {
        "name": graph.name,
        "node_count": len(graph.nodes),
        "edge_count": len(graph.edges),
        "node_types": node_types,
        "edge_types": edge_types,
    }

@app.get("/api/graph/nodes")
async def graph_nodes():
    """Return the nodes of the sample ontology graph."""
    from prism_foundry.backend.graph import GraphNode, GraphEdge, Graph

    graph = Graph(name="SampleOntology")

    node1 = GraphNode(name="Person", node_type="Class")
    node2 = GraphNode(name="Employee", node_type="Class")
    node3 = GraphNode(name="works_at", node_type="Relationship")

    graph.add_node(node1)
    graph.add_node(node2)
    graph.add_node(node3)

    edge1 = GraphEdge(source=node1, target=node2, relationship="is_employee_of")
    edge2 = GraphEdge(source=node1, target=node3, relationship="has_role")

    graph.add_edge(edge1)
    graph.add_edge(edge2)

    return {"name": graph.name, "nodes": [node.to_dict() for node in graph.nodes]}
