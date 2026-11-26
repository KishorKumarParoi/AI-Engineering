from datetime import date, datetime, timezone
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.db.models import MealLog, DailyTarget

router = APIRouter(prefix="/meals", tags=["Meal Tracking & Daily Progress"])


class MealCreateRequest(BaseModel):
    user_id: str = Field(default="demo-user-123")
    meal_type: str = Field(..., description="breakfast, lunch, dinner, snack")
    title: str = Field(..., description="Name or description of meal")
    calories: int = Field(..., ge=0)
    protein_g: float = Field(default=0.0, ge=0.0)
    carbs_g: float = Field(default=0.0, ge=0.0)
    fats_g: float = Field(default=0.0, ge=0.0)
    fiber_g: float = Field(default=0.0, ge=0.0)
    image_url: Optional[str] = None
    detected_items: Optional[List[dict]] = None


class MealResponse(BaseModel):
    id: str
    user_id: str
    log_date: date
    meal_type: str
    title: str
    calories: int
    protein_g: float
    carbs_g: float
    fats_g: float
    fiber_g: float
    created_at: datetime


class DailySummaryResponse(BaseModel):
    date: date
    target_calories: int
    consumed_calories: int
    remaining_calories: int
    target_protein_g: float
    consumed_protein_g: float
    target_carbs_g: float
    consumed_carbs_g: float
    target_fats_g: float
    consumed_fats_g: float
    consumed_water_ml: int
    target_water_ml: int
    burned_calories: int
    streak_days: int
    meals: List[MealResponse]


@router.post(
    "/log",
    response_model=MealResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Log a Meal with Calories and Macros",
)
async def log_meal(payload: MealCreateRequest, db: AsyncSession = Depends(get_db)):
    meal = MealLog(
        user_id=payload.user_id,
        meal_type=payload.meal_type,
        title=payload.title,
        calories=payload.calories,
        protein_g=payload.protein_g,
        carbs_g=payload.carbs_g,
        fats_g=payload.fats_g,
        fiber_g=payload.fiber_g,
        image_url=payload.image_url,
        detected_items=payload.detected_items,
    )
    db.add(meal)
    await db.flush()

    return MealResponse(
        id=meal.id,
        user_id=meal.user_id,
        log_date=meal.log_date,
        meal_type=meal.meal_type,
        title=meal.title,
        calories=meal.calories,
        protein_g=meal.protein_g,
        carbs_g=meal.carbs_g,
        fats_g=meal.fats_g,
        fiber_g=meal.fiber_g,
        created_at=meal.created_at,
    )


@router.get(
    "/daily-summary",
    response_model=DailySummaryResponse,
    status_code=status.HTTP_200_OK,
    summary="Fetch Daily Calorie & Macronutrient Summary",
)
async def get_daily_summary(
    user_id: str = "demo-user-123",
    target_date: Optional[date] = None,
    db: AsyncSession = Depends(get_db),
):
    current_date = target_date or date.today()

    stmt = select(MealLog).where(
        MealLog.user_id == user_id,
        MealLog.log_date == current_date,
    )
    res = await db.execute(stmt)
    meals = res.scalars().all()

    consumed_cals = sum(m.calories for m in meals)
    consumed_protein = round(sum(m.protein_g for m in meals), 1)
    consumed_carbs = round(sum(m.carbs_g for m in meals), 1)
    consumed_fats = round(sum(m.fats_g for m in meals), 1)

    target_cals = 2250
    target_protein = 160.0
    target_carbs = 230.0
    target_fats = 65.0
    target_water = 3000

    meal_responses = [
        MealResponse(
            id=m.id,
            user_id=m.user_id,
            log_date=m.log_date,
            meal_type=m.meal_type,
            title=m.title,
            calories=m.calories,
            protein_g=m.protein_g,
            carbs_g=m.carbs_g,
            fats_g=m.fats_g,
            fiber_g=m.fiber_g,
            created_at=m.created_at,
        )
        for m in meals
    ]

    return DailySummaryResponse(
        date=current_date,
        target_calories=target_cals,
        consumed_calories=consumed_cals,
        remaining_calories=max(0, target_cals - consumed_cals),
        target_protein_g=target_protein,
        consumed_protein_g=consumed_protein,
        target_carbs_g=target_carbs,
        consumed_carbs_g=consumed_carbs,
        target_fats_g=target_fats,
        consumed_fats_g=consumed_fats,
        consumed_water_ml=1850,
        target_water_ml=target_water,
        burned_calories=420,
        streak_days=14,
        meals=meal_responses,
    )
