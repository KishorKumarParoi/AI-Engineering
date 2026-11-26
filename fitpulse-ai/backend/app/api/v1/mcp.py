from typing import List, Dict, Any
from fastapi import APIRouter
from pydantic import BaseModel

from app.ml.tdee_calculator import TDEECalculator, UserBiometrics, ActivityLevel, FitnessGoal, Gender

router = APIRouter(prefix="/mcp", tags=["Model Context Protocol (FastMCP) Tools"])


class MCPToolDefinition(BaseModel):
    name: str
    description: str
    inputSchema: Dict[str, Any]


@router.get("/tools", response_model=List[MCPToolDefinition])
async def list_mcp_tools():
    """Returns FastMCP tool catalog exposing FitPulse AI capabilities to LLM Agents."""
    return [
        MCPToolDefinition(
            name="calculate_personalized_macros",
            description="Computes Basal Metabolic Rate (BMR), TDEE, and daily target grams for Protein, Carbs, Fats, and Fiber based on biometrics and fitness goals.",
            inputSchema={
                "type": "object",
                "properties": {
                    "weight_kg": {"type": "number", "description": "Weight in kilograms"},
                    "height_cm": {"type": "number", "description": "Height in centimeters"},
                    "age": {"type": "integer", "description": "Age in years"},
                    "gender": {"type": "string", "enum": ["male", "female", "other"]},
                    "activity_level": {
                        "type": "string",
                        "enum": ["sedentary", "light", "moderate", "very_active", "extreme"],
                    },
                    "goal": {
                        "type": "string",
                        "enum": [
                            "fat_loss_aggressive",
                            "fat_loss_moderate",
                            "maintenance",
                            "muscle_gain_lean",
                            "muscle_gain_heavy",
                        ],
                    },
                },
                "required": ["weight_kg", "height_cm", "age", "gender", "activity_level", "goal"],
            },
        ),
        MCPToolDefinition(
            name="log_calorie_meal",
            description="Logs an itemized or total calorie entry to the user's daily nutrition journal.",
            inputSchema={
                "type": "object",
                "properties": {
                    "user_id": {"type": "string"},
                    "meal_type": {"type": "string", "enum": ["breakfast", "lunch", "dinner", "snack"]},
                    "title": {"type": "string"},
                    "calories": {"type": "integer"},
                    "protein_g": {"type": "number"},
                    "carbs_g": {"type": "number"},
                    "fats_g": {"type": "number"},
                },
                "required": ["meal_type", "title", "calories"],
            },
        ),
    ]
