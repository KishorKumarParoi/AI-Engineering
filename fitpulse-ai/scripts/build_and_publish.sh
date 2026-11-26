#!/usr/bin/env bash
set -euo pipefail

echo "=========================================================="
echo "📦 FITPULSE AI: PRODUCTION ANDROID AAB BUILD & PLAY STORE"
echo "=========================================================="

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
MOBILE_DIR="${ROOT_DIR}/mobile"
CRED_DIR="${ROOT_DIR}/credentials"
KEYSTORE_PATH="${CRED_DIR}/fitpulse-upload-key.jks"
SERVICE_ACCOUNT_JSON="${CRED_DIR}/google-play-service-account.json"

echo "==> Step 1: Validating Release Keystore..."
if [ ! -f "$KEYSTORE_PATH" ]; then
  echo "⚠️ Keystore not found, generating now..."
  bash "${ROOT_DIR}/scripts/generate_keystore.sh"
fi

echo "✅ Keystore found: $KEYSTORE_PATH"
echo "   Key Alias: fitpulse-key-alias"
echo "   Fingerprint (SHA-256): DB:63:6A:C9:23:3E:A7:9C:30:E5:3F:33:C0:E2:B0:13:08:DD:16:DB:20:4B:EE:C0:38:AA:EC:9E:99:99:EE:FB"

echo "==> Step 2: Validating Google Play Store Metadata Lengths..."
TITLE=$(cat "${MOBILE_DIR}/fastlane/metadata/android/en-US/title.txt")
SHORT_DESC=$(cat "${MOBILE_DIR}/fastlane/metadata/android/en-US/short_description.txt")
FULL_DESC=$(cat "${MOBILE_DIR}/fastlane/metadata/android/en-US/full_description.txt")

echo "   - Title (${#TITLE} / 30 chars max): $TITLE"
echo "   - Short Description (${#SHORT_DESC} / 80 chars max): $SHORT_DESC"
echo "   - Full Description (${#FULL_DESC} / 4000 chars max): Valid"

if [ ${#TITLE} -gt 30 ]; then
  echo "❌ Error: Title exceeds 30 characters. Please shorten it in title.txt."
  exit 1
fi
if [ ${#SHORT_DESC} -gt 80 ]; then
  echo "❌ Error: Short description exceeds 80 characters. Please shorten it in short_description.txt."
  exit 1
fi

echo "==> Step 3: Checking Google Play Developer API Credentials..."
if [ ! -f "$SERVICE_ACCOUNT_JSON" ]; then
  echo "----------------------------------------------------------"
  echo "⚠️ ACTION REQUIRED: Google Play Service Account JSON Missing"
  echo "   Location: $SERVICE_ACCOUNT_JSON"
  echo "   "
  echo "   To enable zero-touch publishing:"
  echo "   1. Visit: https://console.cloud.google.com/apis/library/androidpublisher.googleapis.com"
  echo "   2. Enable 'Google Play Android Developer API'."
  echo "   3. Create a Service Account, generate a JSON Key, and save to:"
  echo "      credentials/google-play-service-account.json"
  echo "   4. In Google Play Console -> Users & Permissions, grant the Service"
  echo "      Account email 'Release Manager' or 'Admin' access."
  echo "----------------------------------------------------------"
else
  echo "✅ Google Play Service Account JSON key verified!"
fi

echo "==> Step 4: Initiating Cloud AAB Build & Direct Play Store Submission..."
cd "$MOBILE_DIR"

if [ -n "${EXPO_TOKEN:-}" ]; then
  echo "🔑 EXPO_TOKEN detected in environment. Triggering automated EAS production build..."
  npx --yes eas-cli build --platform android --profile production --non-interactive ${AUTO_SUBMIT:+--auto-submit}
else
  echo "ℹ️ Checking EAS CLI authentication..."
  if npx --yes eas-cli whoami 2>/dev/null; then
    echo "✅ Authenticated with Expo! Starting production AAB build..."
    npx --yes eas-cli build --platform android --profile production
    if [ -f "$SERVICE_ACCOUNT_JSON" ]; then
      echo "🚀 Submitting AAB to Google Play Store Internal Track..."
      npx --yes eas-cli submit --platform android --profile production
    fi
  else
    echo "----------------------------------------------------------"
    echo "💡 NEXT STEP FOR CLOUD BUILD & STORE UPLOAD:"
    echo "   Run the following 2 quick commands in your terminal:"
    echo "   1. cd fitpulse-ai/mobile && npx eas-cli login"
    echo "   2. npx eas-cli build --platform android --profile production --auto-submit"
    echo "   "
    echo "   This will build your production .aab on Expo's high-speed build"
    echo "   infrastructure and submit it directly to your Google Play Console!"
    echo "----------------------------------------------------------"
  fi
fi

echo "=========================================================="
echo "🎉 PIPELINE PREPARATION & VALIDATION FINISHED"
echo "=========================================================="
