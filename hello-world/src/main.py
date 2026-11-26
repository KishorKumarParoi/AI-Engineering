"""
Enterprise Hello World & Health Check Service
Designed to demonstrate Production DevOps, Kubernetes Probes, GitOps, and MLOps principles.
"""

import os
import socket
import time
from datetime import datetime, timezone
from typing import Any, Dict

from fastapi import FastAPI, Request, Response, status
from fastapi.responses import JSONResponse
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from pydantic import BaseModel

# Prometheus Metrics (RED Method: Rate, Errors, Duration)
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP Requests",
    ["method", "endpoint", "status_code"],
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP Request Latency in seconds",
    ["endpoint"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5),
)

app = FastAPI(
    title="Enterprise Hello World API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# App state variables for readiness simulation
app.state.is_ready = True
app.state.start_time = time.time()


class HelloResponse(BaseModel):
    message: str
    hostname: str
    timestamp: str
    environment: str
    version: str


class HealthResponse(BaseModel):
    status: str
    uptime_seconds: float
    hostname: str
    checks: Dict[str, Any]


@app.middleware("http")
async def prometheus_and_logging_middleware(request: Request, call_next):
    start_time = time.time()
    response: Response = await call_next(request)
    duration = time.time() - start_time

    endpoint = request.url.path
    status_code = str(response.status_code)

    # Record Prometheus metrics
    REQUEST_COUNT.labels(method=request.method, endpoint=endpoint, status_code=status_code).inc()
    REQUEST_LATENCY.labels(endpoint=endpoint).observe(duration)

    # Inject latency header
    response.headers["X-Response-Time"] = f"{duration:.6f}s"
    return response


@app.get("/", response_model=HelloResponse, summary="Hello World Root Endpoint")
async def root() -> HelloResponse:
    """Returns a greeting along with operational metadata."""
    return HelloResponse(
        message="Hello, World from Enterprise Kubernetes & GitOps Platform!",
        hostname=socket.gethostname(),
        timestamp=datetime.now(timezone.utc).isoformat(),
        environment=os.getenv("APP_ENV", "development"),
        version=os.getenv("APP_VERSION", "1.0.0"),
    )


@app.get("/healthz", response_model=HealthResponse, summary="Kubernetes Liveness Probe")
async def healthz() -> HealthResponse:
    """
    Kubernetes Liveness Probe.
    Determines if the container process is alive.
    If this fails (non-200), kubelet kills the container and restarts it.
    """
    uptime = time.time() - app.state.start_time
    return HealthResponse(
        status="healthy",
        uptime_seconds=round(uptime, 2),
        hostname=socket.gethostname(),
        checks={"process": "alive", "memory": "ok"},
    )


@app.get("/readyz", response_model=HealthResponse, summary="Kubernetes Readiness Probe")
async def readyz():
    """
    Kubernetes Readiness Probe.
    Determines if the container is ready to accept user traffic.
    If this fails (503), kubelet removes the Pod from Service Endpoints.
    """
    if not app.state.is_ready:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "not_ready", "reason": "warming_up_or_draining"},
        )

    uptime = time.time() - app.state.start_time
    return HealthResponse(
        status="ready",
        uptime_seconds=round(uptime, 2),
        hostname=socket.gethostname(),
        checks={"database_connection": "mock_connected", "model_weights_loaded": True},
    )


@app.get("/metrics", summary="Prometheus Metrics Scrape Endpoint")
async def metrics():
    """Exposes OpenMetrics / Prometheus metrics for Grafana scraping."""
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)
