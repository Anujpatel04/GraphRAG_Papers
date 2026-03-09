#!/usr/bin/env bash
# Graph-RAG Research Intelligence Platform — start all services
set -e
cd "$(dirname "$0")"

echo "Starting Neo4j, backend, and frontend..."
docker-compose up --build "$@"
