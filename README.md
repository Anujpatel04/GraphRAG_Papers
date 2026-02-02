# Graph-RAG arXiv

Graph-based Retrieval Augmented Generation system using arXiv metadata and Neo4j. Prioritizes graph traversals over vector search for accurate, context-grounded answers.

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
| `POST /query` | Graph retrieval + LLM synthesis |
| `GET /graph/stats` | Node/relationship counts |
| `GET /health` | Service status |

## Project Structure

```
backend/
├── app/
│   ├── main.py          # FastAPI application
│   ├── graph.py         # Neo4j operations
│   ├── retrieval.py     # Query processing
│   └── ingest/          # arXiv data ingestion
└── neo4j/schema.cypher  # Graph constraints

frontend/
└── app/page.tsx         # React UI
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `NEO4J_URI` | Neo4j connection URI |
| `