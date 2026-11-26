# 🚀 Enterprise Hello World: The Complete DevOps, GitOps, Kubernetes & MLOps Blueprint

Welcome to the **Enterprise Hello World** laboratory. This project takes the simplest possible backend program ("Hello World" + Health Check) and wraps it with **industrial Principal Engineer DevOps, GitOps, Kubernetes, Terraform, and MLOps architecture**.

---

## 🧭 Table of Contents
1. [Architecture & System Flow](#1-architecture--system-flow)
2. [FastAPI Production Backend](#2-fastapi-production-backend)
3. [Kubernetes (K8s) Mastery](#3-kubernetes-k8s-mastery)
4. [ArgoCD & GitOps Continuous Delivery](#4-argocd--gitops-continuous-delivery)
5. [Terraform (Infrastructure as Code)](#5-terraform-infrastructure-as-code)
6. [Advanced DevOps: Zero-Downtime Rollouts](#6-advanced-devops-zero-downtime-rollouts)
7. [MLOps Foundations: Scaling from Hello World to LLMs](#7-mlops-foundations-scaling-from-hello-world-to-llms)
8. [Hands-On Quickstart & Single-Command Run](#8-hands-on-quickstart--single-command-run)

---

## 1. Architecture & System Flow

```mermaid
flowchart TD
    Git["Git Repository (Single Source of Truth)"] -->|Webhook / Polling| ArgoCD["ArgoCD Controller (GitOps)"]
    
    subgraph K8s_Cluster["Kubernetes Production Cluster"]
        ArgoCD -->|Reconciles / Auto-Syncs| Ingress["Ingress (Nginx / ALB)"]
        Ingress -->|Routes to Port 80| Service["Service (ClusterIP)"]
        Service -->|Load Balances Traffic| Pod1["Pod 1 (FastAPI)"]
        Service -->|Load Balances Traffic| Pod2["Pod 2 (FastAPI)"]
        Service -->|Load Balances Traffic| Pod3["Pod 3 (FastAPI)"]
        
        HPA["Horizontal Pod Autoscaler (HPA)"] -->|Monitors CPU/Mem| Pod1
        HPA -->|Auto Scales 3 to 10 Replicas| Pod2
    end
    
    Prometheus["Prometheus / Grafana"] -->|Scrapes /metrics| Pod1
```

---

## 2. FastAPI Production Backend

The backend is built with **FastAPI** (`src/main.py`) and implements strict production standards:
* **`GET /`**: Returns the greeting message, container hostname, UTC ISO-8601 timestamp, and deployment environment.
* **`GET /healthz` (Liveness Probe)**: Confirms the Python runtime process is alive and not deadlocked.
* **`GET /readyz` (Readiness Probe)**: Verifies backend dependencies (database connection, ML weights in memory).
* **`GET /metrics`**: OpenMetrics / Prometheus exporter tracking request counts and sub-millisecond latencies using the **RED method** (*Rate, Errors, Duration*).
* **Middleware**: Injects `X-Response-Time` headers and auto-records metrics.

---

## 3. Kubernetes (K8s) Mastery

Kubernetes is a declarative container orchestrator. Instead of manually starting Docker containers, you declare the desired state in YAML, and the control plane constantly reconciles reality to match your declaration.

### Key Primitives in this Project:

| Primitive | File | What It Does |
| :--- | :--- | :--- |
| **Pod** | `k8s/deployment.yaml` | The smallest deployable unit. Wraps one or more tightly-coupled containers sharing network namespace (`localhost`) and storage volumes. |
| **Deployment** | `k8s/deployment.yaml` | Manages Pod replication, declarative rolling updates, self-healing, and rollback history. |
| **Service** | `k8s/service.yaml` | Stable internal virtual IP (`ClusterIP`) and DNS entry that automatically load-balances across healthy Pods matching the `app: hello-world` selector. |
| **Ingress** | `k8s/ingress.yaml` | HTTP(S) reverse proxy that routes external internet domain traffic into internal Kubernetes Services. |
| **HPA** | `k8s/hpa.yaml` | Automatically scales the number of Pod replicas up or down (3 to 10) based on real-time CPU/memory consumption. |

### The Three Probes (Crucial for Zero Downtime):
1. **Startup Probe (`startupProbe`)**:
   * *Purpose:* Protects slow-starting applications (e.g., loading large ML model weights into GPU VRAM).
   * *Behavior:* Disables liveness and readiness checks until the startup probe succeeds.
2. **Liveness Probe (`livenessProbe`)**:
   * *Purpose:* Detects process deadlocks or fatal crashes.
   * *Behavior:* If `/healthz` fails `failureThreshold` times, kubelet **kills the container and restarts it**.
3. **Readiness Probe (`readinessProbe`)**:
   * *Purpose:* Detects temporary overload or dependency failure.
   * *Behavior:* If `/readyz` fails, kubelet **does NOT kill the pod**; it simply removes the pod's IP from the Service endpoint list so no user traffic is routed to it until it recovers.

---

## 4. ArgoCD & GitOps Continuous Delivery

### What is GitOps?
In traditional DevOps (Push CI/CD), a GitHub Actions runner executes `kubectl apply -f k8s/` using administrative credentials. This creates security risks and leads to **configuration drift** (when someone runs `kubectl edit` manually in the cluster).

In **GitOps (Pull CD)**:
1. **Git is the Single Source of Truth**: All infrastructure and application manifests live in Git.
2. **ArgoCD runs inside the Kubernetes cluster**: It watches the Git repository.
3. **Automated Reconciliation**:
   * `prune: true`: If you delete a YAML file in Git, ArgoCD automatically deletes the resource in Kubernetes.
   * `selfHeal: true`: If an engineer runs `kubectl delete deployment` or changes a replica count manually, ArgoCD detects the divergence within seconds and **automatically reverts the cluster back to the Git state**.

---

## 5. Terraform (Infrastructure as Code)

Terraform provisions the physical and virtual cloud foundation before Kubernetes can even exist.
In `terraform/`:
* Multi-AZ VPC (`10.100.0.0/16`) spanning 2 Availability Zones.
* **Public Subnets**: Houses Internet Gateways and Load Balancers.
* **Private Subnets**: Houses EKS/GKE worker nodes with zero public IPs, protected behind NAT Gateways.
* Tagged with `kubernetes.io/role/elb` so Kubernetes AWS Cloud Controller automatically discovers subnets for ingress.

---

## 6. Advanced DevOps: Zero-Downtime Rollouts

### Rolling Updates (`maxSurge` & `maxUnavailable`)
In `k8s/deployment.yaml`:
```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxSurge: 1        # Creates 1 new version pod first
    maxUnavailable: 0  # Guarantees 100% capacity remains online at all times
```
During a deployment of `v1.0.1`:
1. Kubernetes launches Pod 4 (`v1.0.1`).
2. Pod 4 must pass the `startupProbe` and `readinessProbe`.
3. Only once Pod 4 is confirmed healthy does Kubernetes route traffic to it and gracefully terminate Pod 1 (`v1.0.0`) with a `SIGTERM` signal.

---

## 7. MLOps Foundations: Scaling from Hello World to LLMs

How does this exact pattern scale to **Large Language Models (vLLM, Ollama, HuggingFace)** and AI systems?

1. **Hardware Scheduling**: Add GPU resource limits to the container:
   ```yaml
   resources:
     limits:
       nvidia.com/gpu: 1
   ```
2. **Model Caching**: Mount a Kubernetes PersistentVolumeClaim (PVC) or local NVMe hostPath to `/root/.cache/huggingface` so model weights are not downloaded on every pod restart.
3. **Cold-Start Protection**: Use `startupProbe` with `initialDelaySeconds: 60` and `failureThreshold: 30` to give the pod up to 5 minutes to load 14B/70B model weights into VRAM before accepting requests.
4. **Model Drift & Monitoring**: Prometheus scrapes `/metrics` for inference latency and token generation throughput ($tokens/sec$), while OpenTelemetry traces prompts and completions to Langfuse.

---

## 8. Hands-On Quickstart & Single-Command Run

### 1. Test Locally with `uv` and `pytest`:
```bash
make test
```

### 2. Run Single-Command Local Deployment:
```bash
./deploy.sh
```

### 3. Teardown All Resources ($0.00 Clean State):
```bash
./clear.sh
```
