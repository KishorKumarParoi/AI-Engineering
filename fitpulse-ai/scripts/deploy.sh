#!/usr/bin/env bash
set -euo pipefail

echo "=========================================================="
echo "🚀 FITPULSE AI: PRODUCTION SINGLE-COMMAND DEPLOYMENT"
echo "=========================================================="

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

echo "==> Step 1: Validating Environment Dependencies..."
command -v docker >/dev/null 2>&1 || { echo "❌ Docker is required but not installed. Aborting."; exit 1; }

echo "==> Step 2: Spinning up Production Infrastructure via Docker Compose..."
cd "${ROOT_DIR}/infra"
docker compose up -d --build

echo "==> Step 3: Awaiting Database and Backend Health..."
MAX_RETRIES=20
COUNT=0
HEALTHY=false

while [ $COUNT -lt $MAX_RETRIES ]; do
  if curl -s http://localhost:8000/health | grep -q '"status":"healthy"'; then
    HEALTHY=true
    break
  fi
  echo "Waiting for backend service to become healthy... ($((COUNT+1))/$MAX_RETRIES)"
  sleep 3
  COUNT=$((COUNT+1))
done

if [ "$HEALTHY" = true ]; then
  echo "✅ FitPulse AI Backend is HEALTHY at http://localhost:8000"
  echo "   - Interactive Swagger API Docs: http://localhost:8000/api/v1/docs"
  echo "   - Prometheus Metrics:          http://localhost:8000/metrics"
else
  echo "⚠️ Warning: Backend health check timed out. Inspect logs via 'docker compose logs -f backend'."
fi

echo "=========================================================="
echo "🎉 DEPLOYMENT COMPLETED SUCCESSFULLY"
echo "=========================================================="
