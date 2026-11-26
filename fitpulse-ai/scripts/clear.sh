#!/usr/bin/env bash
set -euo pipefail

echo "=========================================================="
echo "🧹 FITPULSE AI: $0.00 FULL TEARDOWN SCRIPT"
echo "=========================================================="

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

echo "==> Stopping and removing all Docker containers, networks, and volumes..."
cd "${ROOT_DIR}/infra"
docker compose down -v --remove-orphans || true

echo "==> Cleaning local transient build caches..."
rm -rf "${ROOT_DIR}/backend/.pytest_cache" || true
rm -rf "${ROOT_DIR}/backend/__pycache__" || true
rm -rf "${ROOT_DIR}/mobile/.expo" || true
rm -rf "${ROOT_DIR}/mobile/android/app/build" || true

echo "=========================================================="
echo "✅ TEARDOWN COMPLETE — $0.00 INFRASTRUCTURE RESIDUALS"
echo "=========================================================="
