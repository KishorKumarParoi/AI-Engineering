#!/usr/bin/env bash
set -euo pipefail

echo "========================================================="
echo "🚀 STARTING LOCAL DEV & TEST PIPELINE"
echo "========================================================="

# 1. Run unit tests
echo ">>> Running pytest test suite..."
PYTHONPATH=. uv run --with fastapi --with "uvicorn[standard]" --with pydantic --with prometheus-client --with pytest --with httpx pytest tests/ -v

# 2. Build Docker container
echo ">>> Building container image..."
docker build -t enterprise-hello-world:v1.0.0 .

# 3. Spin up docker-compose
echo ">>> Starting service via docker-compose..."
docker compose up -d

# 4. Wait for healthy check
echo ">>> Waiting for service to report healthy..."
for i in {1..10}; do
  if curl -s http://localhost:8000/healthz | grep -q "healthy"; then
    echo "✅ Service is HEALTHY on http://localhost:8000"
    break
  fi
  sleep 1
done

echo ""
echo "🎯 Test endpoints:"
echo "  - GET  /         -> $(curl -s http://localhost:8000/)"
echo "  - GET  /healthz  -> $(curl -s http://localhost:8000/healthz)"
echo "  - GET  /readyz   -> $(curl -s http://localhost:8000/readyz)"
echo "  - GET  /metrics  -> Prometheus scrape active"
