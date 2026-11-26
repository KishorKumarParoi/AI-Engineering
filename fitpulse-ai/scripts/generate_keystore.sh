#!/usr/bin/env bash
set -euo pipefail

echo "=========================================================="
echo "🔑 ANDROID RELEASE UPLOAD KEYSTORE GENERATION"
echo "=========================================================="

KEYSTORE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../credentials" && pwd 2>/dev/null || mkdir -p "$(dirname "${BASH_SOURCE[0]}")/../credentials" && cd "$(dirname "${BASH_SOURCE[0]}")/../credentials" && pwd)"
KEYSTORE_PATH="${KEYSTORE_DIR}/fitpulse-upload-key.jks"
KEY_ALIAS="fitpulse-key-alias"

if [ -f "$KEYSTORE_PATH" ]; then
  echo "⚠️ Keystore already exists at: $KEYSTORE_PATH"
  echo "   Skipping creation to avoid invalidating existing Play Store signing hashes."
  exit 0
fi

KEYSTORE_PASS="${FITPULSE_KEYSTORE_PASSWORD:?Set FITPULSE_KEYSTORE_PASSWORD in environment before generating keystore}"

echo "==> Generating RSA 2048-bit Keystore with 10,000 days validity..."
keytool -genkeypair -v \
  -storetype PKCS12 \
  -keystore "$KEYSTORE_PATH" \
  -alias "$KEY_ALIAS" \
  -keyalg RSA \
  -keysize 2048 \
  -validity 10000 \
  -dname "CN=FitPulse AI, OU=Engineering, O=FitPulse, L=San Francisco, ST=CA, C=US" \
  -storepass "$KEYSTORE_PASS" \
  -keypass "$KEYSTORE_PASS"

echo "✅ Keystore created successfully at: $KEYSTORE_PATH"
echo "   Alias: $KEY_ALIAS"
echo "   Store Password: [set via FITPULSE_KEYSTORE_PASSWORD env var]"
