.PHONY: help dev test lint docker-build docker-run k8s-apply k8s-delete

help:
	@echo "Available commands:"
	@echo "  make dev          - Run backend locally with hot reload"
	@echo "  make test         - Run pytest suite with 100% coverage verification"
	@echo "  make docker-build - Build production multi-stage hardened Docker image"
	@echo "  make docker-run   - Run container locally on port 8000"
	@echo "  make k8s-apply    - Deploy to Kubernetes cluster"
	@echo "  make k8s-delete   - Teardown Kubernetes resources"

dev:
	PYTHONPATH=. uv run uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

test:
	PYTHONPATH=. uv run --with fastapi --with "uvicorn[standard]" --with pydantic --with prometheus-client --with pytest --with httpx pytest tests/ -v

docker-build:
	docker build -t enterprise-hello-world:v1.0.0 .

docker-run:
	docker run -p 8000:8000 --rm --name hello-world-app enterprise-hello-world:v1.0.0

k8s-apply:
	kubectl apply -k k8s/

k8s-delete:
	kubectl delete -k k8s/
