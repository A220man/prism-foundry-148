# Changelog

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- `GET /api/graph/nodes` endpoint returning the nodes of the sample ontology graph
- `test_graph_nodes_endpoint` test in test_api.py

## 1.1.1 — $(date +%Y-%m-%d)
### Added
- `edge_types` field to `GET /api/graph/stats` endpoint returning edge relationship type distribution

## 1.1.0 — work-in-progress checkpoint
Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint
Partial code published for continued development. Known issues: STATUS.md.

## [0.1.1] - `{{date}}`
### Added
- `GET /api/graph/stats` endpoint returning graph statistics (node count, edge count, node type distribution)
- `test_graph_stats_endpoint` test in test_api.py

## [0.1.0] - 2026-12-04
### Added
- Basic FastAPI skeleton with `/` and `/health` endpoints
- Ontology graph building capability (GraphNode, GraphEdge, Graph classes)
- API endpoint `GET /api/graph` returning sample ontology graph
- Test suite with 10 passing tests
