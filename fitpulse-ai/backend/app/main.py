import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

try:
    from prometheus_client import Counter, Histogram, make_asgi_app
    REQUEST_COUNT = Counter(
        "fitpulse_http_requests_total",
        "Total HTTP Requests",
        ["method", "endpoint", "status_code"],
    )
    REQUEST_LATENCY = Histogram(
        "fitpulse_http_request_duration_seconds",
        "HTTP Request Latency in Seconds",
        ["endpoint"],
    )
    HAS_PROMETHEUS = True
except ImportError:
    HAS_PROMETHEUS = False

from app.core.config import settings
from app.api.v1 import nutrition, vision, meals, auth, mcp

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Enterprise Multi-Platform AI Fitness & Calorie Tracking Backend",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url=f"{settings.API_V1_STR}/docs",
    redoc_url=f"{settings.API_V1_STR}/redoc",
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    endpoint = request.url.path

    if HAS_PROMETHEUS:
        REQUEST_LATENCY.labels(endpoint=endpoint).observe(duration)
        REQUEST_COUNT.labels(
            method=request.method, endpoint=endpoint, status_code=response.status_code
        ).inc()
    response.headers["X-Process-Time-Sec"] = f"{duration:.4f}"
    return response


# Mount Prometheus metrics endpoint if available
if HAS_PROMETHEUS:
    metrics_app = make_asgi_app()
    app.mount("/metrics", metrics_app)

# Include API v1 Routers
app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(nutrition.router, prefix=settings.API_V1_STR)
app.include_router(vision.router, prefix=settings.API_V1_STR)
app.include_router(meals.router, prefix=settings.API_V1_STR)
app.include_router(mcp.router, prefix=settings.API_V1_STR)


@app.get("/health", tags=["Health & System Status"])
async def health_check():
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "environment": "production",
    }
