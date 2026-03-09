# Graph-RAG Research Intelligence Platform

Modular research intelligence platform using arXiv metadata and Neo4j. Graph traversals and LLM reasoning power multiple independent tools: QA, graph exploration, citations, trends, insights, gap finding, recommendations, and timelines.

## Tech Stack

**Backend:** FastAPI, Neo4j, LangChain  
**Frontend:** Next.js, Tailwind CSS  
**Infrastructure:** Docker Compose

## Quick Start

```bash
# Start all services
docker-compose up --build

# Access points
# - Frontend: http://localhost:3000
# - API: http://localhost:8000
# - Neo4j Browser: http://localhost:7474
```

## Graph Schema

```
(Paper {id, title, year, abstract})
  -[:WRITTEN_BY]-> (Author {name})
  -[:HAS_TOPIC]-> (Topic {name})
```

## API

| Endpoint | Description |
|----------|-------------|
| `POST /query` | Graph-RAG question answering |
| `GET /graph/explore` | Graph nodes, relationships, metadata |
| `GET /graph/stats` | Node/relationship counts |
| `GET /citations/{paper_id}` | Citing and referenced papers |
| `GET /trends/topic/{topic}` | Yearly publication counts by topic |
| `POST /insights` | Extract methods, datasets, contributions from a paper |
| `POST /gaps` | Research gap suggestions for a topic |
| `GET /recommendations/{paper_id}` | Related papers by graph proximity |
| `GET /timeline/{topic}` | Chronological papers by topic |
| `GET /health` | Service status |

## Project Structure

```
backend/app/
├── main.py              # FastAPI app, mounts routers
├── modules/              # Per-feature routers
│   ├── rag_query.py     # POST /query
│   ├── graph_explorer.py
│   ├── citation_network.py
│   ├── research_trends.py
│   ├── paper_insights.py
│   ├── gap_finder.py
│   ├── recommender.py
│   └── timeline.py
├── services/
│   ├── graph_service.py
│   ├── llm_service.py
│   └── embedding_service.py
├── graph.py, retrieval.py, llm.py, models.py, config.py
└── ingest/

frontend/app/
├── page.tsx             # Dashboard (navigation)
├── query/page.tsx
├── graph-explorer/page.tsx
├── citation-network/page.tsx
├── research-trends/page.tsx
├── insights/page.tsx
├── gap-finder/page.tsx
├── recommendations/page.tsx
└── timeline/page.tsx
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `NEO4J_URI` | Neo4j connection URI |
| `