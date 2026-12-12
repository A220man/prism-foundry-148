# Prism Foundry — Ryan Vo

Current version: `1.2.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


**Auto Ontology** - Python framework for building semantic, graph-based reasoning layers over data.

It enables deterministic query generation, better context retrieval, and more explainable AI for LLM and agent workflows.

## Version 0.1.0

### Features
- **Basic API**: FastAPI skeleton with `/` and `/health` endpoints
- **Ontology Graph**: `GraphNode`, `GraphEdge`, `Graph` classes for building semantic graphs
- **API endpoint**: `GET /api/graph` returns a sample ontology graph as JSON

### Installation
```bash
pip install -e .
```

### Usage
```python
from fastapi import FastAPI
from prism_foundry.backend.main import app

# The app is already configured with:
# - GET / → {"message": "Prism Foundry API", "version": "0.1.0"}
# - GET /health → {"status": "healthy"}
# - GET /api/graph → Sample ontology graph
```

### Development
```bash
# Run the server
uvicorn prism_foundry.backend.main:app --reload

# Run tests
python3 -m pytest
```

Maintainer: Ryan Vo <ryandtvo@gmail.com>
