#!/usr/bin/env bash
set -euo pipefail

echo "========================================================="
echo "🛑 TEARING DOWN ALL SERVICES ($0.00 TEARDOWN)"
echo "========================================================="

docker compose down -v --remove-orphans || true
docker rmi enterprise-hello-world:v1.0.0 2>/dev/null || true

echo "✅ Teardown complete. Zero dangling processes."
