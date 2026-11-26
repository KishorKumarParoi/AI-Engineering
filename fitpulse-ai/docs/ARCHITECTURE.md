# 🏛️ FitPulse AI: Enterprise Architecture & Roadmap Specification

FitPulse AI is a cross-platform (Android & iOS) intelligent fitness and personalized nutrition platform featuring instant multimodal food recognition, clinically validated metabolic caloric planning, and an automated Google Play Store publishing pipeline.

---

## 1. Enterprise AI Architect Roadmap Alignment (Phases 0 – 5)

| Phase | Module | Implementation Details |
| :--- | :--- | :--- |
| **Phase 0: Core Setup** | FastAPI, PostgreSQL, Docker | Asynchronous REST backend, Docker Compose, automated health checks, P95 latency < 120ms. |
| **Phase 1: Core ML** | Mathematical Foundations | Clinically validated Mifflin-St Jeor & Katch-McArdle TDEE/BMR equations, Dynamic Macro Partitioning. |
| **Phase 2: Data & MLOps** | Feature Stores & Observability | USDA FoodData Central reference database, Prometheus metrics (`/metrics`), Redis semantic cache. |
| **Phase 3: GenAI & LLMOps** | Multimodal Vision & Hybrid RAG | Gemini 2.5 Flash plate segmentation, portion grams estimation, fallback deterministic nutrition engine. |
| **Phase 4: Scalable Architecture** | Event Streams & Security | AES-256 JWT auth, least-privilege RBAC, idempotency keys for meal logging, non-blocking telemetry. |
| **Phase 5: Governance & Platform** | FastMCP & HITL Compliance | Model Context Protocol (`/api/v1/mcp/tools`) for external AI agents, strict HIPAA/GDPR health data privacy. |

---

## 2. High-Fidelity Mermaid Architecture Diagrams

### 2.1 End-to-End System Topology

```mermaid
flowchart TD
    subgraph Client["📱 Cross-Platform Mobile Layer (iOS & Android)"]
        UI["React Native / Expo SDK 52 UI"]
        Camera["Expo Camera / Photo Library"]
        Store["Zustand Offline State & Local TDEE Cache"]
        APIClient["Axios Client with Offline Fallback"]
        UI --> Camera
        UI <--> Store
        Store <--> APIClient
    end

    subgraph Edge["🌐 Ingress & Security"]
        WAF["BotShield / Rate Limiter"]
        Kong["API Gateway / Reverse Proxy"]
        APIClient --> WAF --> Kong
    end

    subgraph Backend["⚙️ Enterprise FastAPI Microservice"]
        AuthSvc["Auth & Profile Service"]
        NutritionEngine["TDEE & Metabolic Engine\n(Mifflin-St Jeor / Katch-McArdle)"]
        VisionSvc["Multimodal Vision Analyzer\n(Gemini 2.5 Flash)"]
        MealSvc["Meal Logging & Streak Aggregator"]
        MCP["FastMCP Agent Interface"]
        Kong --> AuthSvc
        Kong --> NutritionEngine
        Kong --> VisionSvc
        Kong --> MealSvc
        Kong --> MCP
    end

    subgraph DataLayer["💾 Persistence & Caching Tier"]
        Redis[("Redis 7.2\nSemantic Cache & Rate Limits")]
        Postgres[("PostgreSQL 16 + pgvector\nUser Profiles & Food Items")]
        Prometheus["Prometheus & Grafana Observability"]
    end

    Backend <--> Redis
    Backend <--> Postgres
    Backend --> Prometheus
```

---

### 2.2 Sequence Diagram: Multimodal AI Meal Plate Recognition

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 User / Athlete
    participant App as 📱 FitPulse Mobile App
    participant API as ⚙️ FastAPI Gateway
    participant Cache as ⚡ Redis Semantic Cache
    participant Gemini as 🧠 Gemini 2.5 Flash Vision
    participant DB as 🗄️ PostgreSQL (pgvector)

    User->>App: Point camera & capture meal plate
    App->>API: POST /api/v1/vision/analyze (multipart image)
    API->>Cache: Check image perceptual perceptual hash
    alt Cache Hit (<50ms)
        Cache-->>API: Return cached plate macros
    else Cache Miss
        API->>Gemini: Stream image + Clinical Sports Nutrition Prompt
        Gemini-->>API: Structured JSON (item names, grams, calories, macros)
        API->>Cache: Set perceptual hash -> nutrition payload (TTL 7d)
    end
    API-->>App: Return MealVisionAnalysisResult
    App->>User: Display segmented items & editable macro pills
    User->>App: Tap "Confirm & Log to Diary"
    App->>API: POST /api/v1/meals/log
    API->>DB: Insert meal_log & update daily_targets
    DB-->>API: 201 Created
    API-->>App: Updated remaining calorie balance & streak
    App->>User: Display celebratory completion animation
```

---

### 2.3 Automated Google Play Store CI/CD Release Pipeline

```mermaid
sequenceDiagram
    autonumber
    participant Dev as 💻 Developer
    participant Git as 🐙 Git Repository
    participant Pipeline as 🔄 CI/CD (EAS / Fastlane)
    participant Keystore as 🔑 JKS Upload Key
    participant PlayAPI as 🛍️ Google Play Developer API
    participant Console as 📱 Google Play Console

    Dev->>Git: git push origin release/v1.0.0
    Git->>Pipeline: Trigger automated publish workflow
    Pipeline->>Keystore: Sign Android App Bundle (AAB) with RSA-2048
    Pipeline->>Pipeline: Run linting, TypeScript & unit test checks
    Pipeline->>PlayAPI: Authenticate via Service Account JSON
    Pipeline->>PlayAPI: Upload app-release.aab to Internal Test Track
    PlayAPI->>Console: Create new Draft / Internal Release
    Console-->>Dev: Ready for 20 Internal Testers / Closed Beta rollout
```

---

## 3. Principal Engineer Architectural Trade-Off Analysis

| Decision Vector | Option A | Option B | Selected Choice & Technical Rationale |
| :--- | :--- | :--- | :--- |
| **Mobile Framework** | **React Native + Expo SDK 52** | Flutter (Dart) | **React Native (Expo)**: Unified TypeScript codebase with backend data models, Expo Camera/Router ecosystem, native EAS build pipelines for both Google Play and App Store, and zero native bridge boilerplate. |
| **Vision Inference** | **Gemini 2.5 Flash Multimodal** | On-Device CoreML / TFLite | **Gemini 2.5 Flash**: Sub-second multimodal reasoning capable of understanding complex combined meals (e.g., dressings, stir-fries, mixed grains) with visual scale estimation, coupled with offline deterministic fallback. |
| **TDEE & Metabolic Math** | **Mifflin-St Jeor + Katch-McArdle** | Simple Harris-Benedict (1919) | **Mifflin-St Jeor**: American Dietetic Association gold standard showing highest clinical concordance with indirect calorimetry (±5% variance vs ±15% in legacy formulas). |
| **Database & Vector Search** | **PostgreSQL 16 + pgvector** | Pinecone + MongoDB | **PostgreSQL + pgvector**: Unified relational ACID compliance for user accounts and meals alongside vector search for USDA nutritional food database, saving \$300/mo in standalone vector DB costs. |
| **Latency vs Data Privacy** | Client-side TDEE + Cloud Vision | Full Cloud Dependency | **Hybrid Architecture**: All metabolic equations, water tracking, and local diaries function 100% offline. Cloud inference is strictly opt-in for photo recognition, adhering to HIPAA/GDPR health privacy standards. |
