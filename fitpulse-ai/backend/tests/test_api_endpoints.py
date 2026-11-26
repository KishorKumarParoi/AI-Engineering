import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_health_endpoint():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "FitPulse" in data["service"]


@pytest.mark.asyncio
async def test_nutrition_calculation_endpoint():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        payload = {
            "weight_kg": 75.0,
            "height_cm": 175.0,
            "age": 28,
            "gender": "male",
            "activity_level": "moderate",
            "goal": "fat_loss_moderate",
            "training_days_per_week": 4,
        }
        response = await client.post("/api/v1/nutrition/calculate", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert "calories" in data
        assert "protein_g" in data
        assert "carbs_g" in data
        assert "fats_g" in data
        assert data["calories"] > 1200
