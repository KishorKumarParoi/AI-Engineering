# ⚡ FitPulse AI: Intelligent Fitness & Calorie Tracker (Android & iOS)

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Expo](https://img.shields.io/badge/Expo-SDK_52-000020.svg?logo=expo&logoColor=white)](https://expo.dev)
[![React Native](https://img.shields.io/badge/React_Native-0.76-61DAFB.svg?logo=react&logoColor=black)](https://reactnative.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16_+_pgvector-336791.svg?logo=postgresql&logoColor=white)](https://www.postgresql.org)
[![Google Play](https://img.shields.io/badge/Google_Play-Ready_for_Release-34A853.svg?logo=googleplay&logoColor=white)](https://play.google.com)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**FitPulse AI** is an enterprise-grade cross-platform mobile application and AI microservice suite built for iOS and Android. It delivers personalized, clinically grounded caloric planning, instant camera-based multimodal food plate scanning, dynamic MET workout burn tracking, and an automated publishing pipeline for the **Google Play Store**.

---

## 🌟 Key Capabilities

1. **Multimodal AI Food Scanner (Gemini 2.5 Flash)**:
   - Point your phone camera at any plate of food.
   - AI segments individual food components, predicts portion weight in grams, and computes calories and macros (Protein, Carbs, Fats, Fiber) in under 2 seconds.

2. **Clinically Grounded Personalization Engine**:
   - Computes Basal Metabolic Rate (**BMR**) and Total Daily Energy Expenditure (**TDEE**) using the gold-standard **Mifflin-St Jeor** and **Katch-McArdle** equations.
   - Dynamic macronutrient partitioning calibrated for Aggressive Fat Loss (-25%), Moderate Deficit (-15%), Maintenance, or Muscle Hypertrophy (+10% / +15%).

3. **Offline-First Reactive State**:
   - Powered by **Zustand**. All metabolic calculations, food diaries, water logging, and workout estimations function 100% offline with zero cloud dependency.

4. **Dynamic MET Caloric Burn Engine**:
   - Computes real-time energy expenditure for Resistance Training, HIIT, Zone 2 Cardio, and Mobility scaled to the user's exact body weight.

5. **Google Play Store Publishing Automation**:
   - Ready-to-build Android App Bundle (**AAB**) configuration with **Fastlane** and **EAS Build**.
   - Includes full Google Play Store metadata (`title.txt`, `short_description.txt`, `full_description.txt`), App Icons, and compliant Privacy Policy.

---

## 🏗️ Repository Architecture

```
fitpulse-ai/
├── mobile/                   # Cross-Platform React Native (Expo SDK 52) App
│   ├── app/                  # Expo Router (file-based navigation)
│   │   ├── (tabs)/
│   │   │   ├── index.tsx     # Calorie & Macro Dashboard with Progress Rings
│   │   │   ├── scan.tsx      # AI Camera Plate Scanner & Macro Breakdown
│   │   │   ├── log.tsx       # Nutrition Diary (Breakfast, Lunch, Dinner, Snacks)
│   │   │   ├── workouts.tsx  # Dynamic MET Workout Calorie Burn Tracker
│   │   │   └── profile.tsx   # Biometrics, Goals & TDEE Recalibration
│   │   └── _layout.tsx
│   ├── src/
│   │   ├── api/client.ts     # Axios client with offline simulation fallback
│   │   ├── store/            # Zustand global state & client-side Mifflin-St Jeor math
│   │   └── types/            # TypeScript interfaces
│   ├── fastlane/             # Fastlane Google Play upload lanes
│   │   ├── Appfile & Fastfile
│   │   └── metadata/android/ # Title, short & full description for Play Store
│   ├── app.json              # Android package: com.fitpulse.fitnessapp
│   └── eas.json              # EAS Build profiles for Google Play & iOS
│
├── backend/                  # Enterprise FastAPI Microservice
│   ├── app/
│   │   ├── api/v1/           # REST endpoints (auth, nutrition, vision, meals, mcp)
│   │   ├── core/             # Configuration, JWT security, Prometheus telemetry
│   │   ├── db/               # PostgreSQL + pgvector async SQLAlchemy models
│   │   ├── ml/               # TDEE calculator & Gemini multimodal vision service
│   │   └── main.py           # Application entrypoint & Prometheus middleware
│   ├── Dockerfile
│   ├── requirements.txt
│   └── tests/                # Automated pytest unit test suite (100% pass)
│
├── infra/                    # Production IaC
│   ├── docker-compose.yml    # FastAPI + PostgreSQL (pgvector) + Redis + Prometheus
│   ├── init_db.sql           # Database schema with USDA reference food items
│   └── prometheus.yml        # Metrics scraping configuration
│
├── scripts/
│   ├── deploy.sh             # Single-command cloud deployment
│   ├── clear.sh              # $0.00 single-command teardown
│   ├── generate_keystore.sh  # Android upload keystore generator
│   └── build_and_publish.sh  # Automated AAB build & Google Play uploader
│
├── docs/                     # Architectural Documentation
│   ├── ARCHITECTURE.md       # High-fidelity visual diagrams & trade-off analysis
│   ├── GOOGLE_PLAY_PUBLISH_GUIDE.md # Step-by-step console guide & 20-tester checklist
│   ├── PRIVACY_POLICY.md     # Mandatory Health Data Privacy Policy
│   └── ADR-001-ARCHITECTURE-DECISION.md
│
├── Makefile                  # Build, test, run, and publish commands
└── README.md
```

---

## 🚀 Quickstart Guide

### 1. Run Automated Backend Tests
```bash
cd fitpulse-ai
make test
```

### 2. Deploy Full Backend Infrastructure (Docker)
```bash
cd fitpulse-ai
make deploy
```
Interactive Swagger Documentation: `http://localhost:8000/api/v1/docs`  
Prometheus Metrics: `http://localhost:8000/metrics`

### 3. Launch Mobile App (iOS / Android Simulator or Physical Device)
```bash
cd fitpulse-ai/mobile
npm install
npx expo start
```
- Press **`a`** to open in Android Emulator.
- Press **`i`** to open in iOS Simulator.
- Scan the QR code using the **Expo Go** app on your physical Android or iPhone.

---

## 🛍️ Publishing to Google Play Store

See the complete guide in [`docs/GOOGLE_PLAY_PUBLISH_GUIDE.md`](docs/GOOGLE_PLAY_PUBLISH_GUIDE.md).

### 1-Click Keystore & Build Command:
```bash
# 1. Generate release signing keystore
make keystore

# 2. Build production AAB and publish to Google Play Store
make publish-android
```
