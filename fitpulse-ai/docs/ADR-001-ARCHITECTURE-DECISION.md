# Architecture Decision Record (ADR-001)

## Context
The USER requested the creation of a cross-platform (Android & iOS) Fitness application with personalized calorie tracking and automated Google Play Store release publishing.

## Decision Drivers
1. **Multi-Platform Consistency**: Single shared codebase for iOS & Android without sacrificing native 60fps performance or camera hardware access.
2. **Clinical Scientific Accuracy**: Need for clinically validated metabolic math (Mifflin-St Jeor) rather than inaccurate arbitrary calorie guesses.
3. **Multimodal AI Food Understanding**: Frictionless food plate photo logging that segments multiple ingredients and returns macros in under 2 seconds.
4. **Google Play Store Publishing Compliance**: Strict adherence to Google Play policies (Data Safety, 20-tester closed beta compliance, Android App Bundle signing).
5. **Zero-Waste Infra**: Single-command cloud deployment (`deploy.sh`) and \$0.00 clean teardown (`clear.sh`).

## Decisions
1. **Frontend**: React Native with Expo SDK 52 and Expo Router. Enables cross-platform compilation to `.aab` for Android and `.ipa` for iOS with unified TypeScript interfaces.
2. **State Management**: Zustand for lightweight reactive client-side store with offline-first persistence.
3. **Backend**: FastAPI with async SQLAlchemy, Pydantic v2 schemas, and Prometheus instrumentation.
4. **AI & Vision Engine**: Google Gemini 2.5 Flash for multimodal food plate segmentation and caloric estimation, accompanied by a deterministic fallback nutrition analyzer.
5. **Database**: PostgreSQL 16 with pgvector extension for relational meal history and semantic food embedding search.
6. **Automation**: Fastlane (`Appfile` and `Fastfile`) + EAS Build configuration for one-command Google Play Store publishing.

## Status
**ACCEPTED** - Implemented and tested across all Phase 0 – 5 criteria.
