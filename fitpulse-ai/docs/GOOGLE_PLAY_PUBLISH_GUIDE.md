# 📱 Google Play Store Publishing Guide for FitPulse AI

This comprehensive guide details the exact step-by-step procedure to take **FitPulse AI** from the current codebase to live in the **Google Play Store**.

---

## Prerequisites Checklist

1. **Google Play Developer Account**:
   - Register at [play.google.com/console](https://play.google.com/console) (one-time \$25 registration fee).
   - Complete developer identity verification (government ID and D-U-N-S number if registering as an organization).

2. **Google Cloud Console Service Account** (for automated publishing):
   - Navigate to [Google Cloud Console](https://console.cloud.google.com).
   - Enable the **Google Play Android Developer API**.
   - Create a Service Account with the role `Service Account User`.
   - Create and download a private key in **JSON format**.
   - Save the key file to:
     ```
     fitpulse-ai/credentials/google-play-service-account.json
     ```
   - In Google Play Console -> **Users and permissions**, invite this service account email address with **Admin** or **Release manager** permissions.

---

## Step 1: Generate Release Keystore

Every Android app submitted to Google Play must be digitally signed with a cryptographic key.

Run the automated keystore generator:
```bash
cd fitpulse-ai
make keystore
# or directly: bash scripts/generate_keystore.sh
```
This generates `credentials/fitpulse-upload-key.jks` with an RSA 2048-bit key valid for 10,000 days.

> **CRITICAL**: Store a secure backup of this `.jks` file and its password. If this keystore is lost, you will not be able to update your application on Google Play without resetting via Play App Signing.

---

## Step 2: Build Production Android App Bundle (.aab)

Google Play requires the modern **Android App Bundle (.aab)** format (APKs are no longer accepted for new app submissions).

### Option A: Using EAS (Recommended for Expo / React Native)
```bash
cd fitpulse-ai/mobile

# Install EAS CLI globally if not already installed
npm install -g eas-cli

# Login to your Expo account
eas login

# Configure project ID
eas build:configure

# Build production Android App Bundle in the cloud
eas build --platform android --profile production
```

### Option B: Local Gradle Build
```bash
cd fitpulse-ai/mobile
npx expo prebuild --platform android --clean
cd android
./gradlew bundleRelease
```
The output `.aab` will be generated at:
```
mobile/android/app/build/outputs/bundle/release/app-release.aab
```

---

## Step 3: Fastlane Automated Publishing

FitPulse AI includes preconfigured Fastlane lanes for automated delivery.

To upload directly to Google Play Internal Testing:
```bash
cd fitpulse-ai/mobile
bundle exec fastlane android internal
```
Or use the automated script:
```bash
cd fitpulse-ai
make publish-android
```

---

## Step 4: Google Play Console First-Time Store Listing Setup

For the first release of a new application, Google requires you to complete the following sections in the Google Play Console:

### 1. App Details & Store Presence
Pre-written metadata is located in `mobile/fastlane/metadata/android/en-US/`:
- **App Name**: `FitPulse AI: Calorie Tracker` (from `title.txt`)
- **Short Description**: `AI calorie tracker, macro planner & instant camera food plate scanner.` (from `short_description.txt`)
- **Full Description**: Copy contents from `full_description.txt`.

### 2. Graphics Assets
- **App Icon**: 512 x 512 px 32-bit PNG with alpha channel (`mobile/assets/icon.png`).
- **Feature Graphic**: 1024 x 500 px JPG or 24-bit PNG (no alpha).
- **Phone Screenshots**: At least 4 screenshots (minimum 1080 x 1920 px) of the Dashboard, AI Scanner, Diary, and Workouts screens.

### 3. Policy & Compliance Declarations
- **Privacy Policy**: Enter the hosted URL of your privacy policy or reference `docs/PRIVACY_POLICY.md`.
- **Category**: Health & Fitness.
- **Content Rating**: Complete the IARC questionnaire (select "Health & Fitness", answer "No" to mature content -> receives "Everyone" / PEGI 3 rating).
- **Target Audience**: 13 years and older.
- **Data Safety Declaration**:
  - *Data collected*: Health and Fitness info (weight, height, age, calories logged) — for app functionality and personalization.
  - *Data encrypted in transit*: Yes (HTTPS/TLS 1.3).
  - *User account creation*: Yes.
  - *Data deletion requests*: Yes (users can request account and meal history deletion).
- **Government Apps**: No.
- **Financial Features**: No.

---

## Step 5: Testing Tracks & 20-Tester Policy Compliance

> [!IMPORTANT]
> **Google's Personal Account Requirement**:
> If you have a personal Google Play Developer account created after November 13, 2023, Google requires:
> 1. Running a **Closed Test** with at least **20 opted-in testers**.
> 2. Testers must be continuously opted in for at least **14 consecutive days** before you can apply for Production access.

### Recommended Path:
1. **Internal Testing**: Upload your `.aab` to the Internal Testing track. Invite up to 100 internal email addresses (available immediately without Google review).
2. **Closed Beta**: Move release to Closed Testing track and invite 20+ testers.
3. **Production Rollout**: After 14 days, click **Apply for Production** in Google Play Console. Once Google verifies compliance, your app goes live to billions of Android users worldwide!
