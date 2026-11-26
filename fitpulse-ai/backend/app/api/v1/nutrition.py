from fastapi import APIRouter, HTTPException, status
from app.ml.tdee_calculator import (
    TDEECalculator,
    UserBiometrics,
    MacroBreakdown,
)

router = APIRouter(prefix="/nutrition", tags=["Personalized Nutrition & TDEE"])


@router.post(
    "/calculate",
    response_model=MacroBreakdown,
    status_code=status.HTTP_200_OK,
    summary="Calculate Personalized TDEE and Macro Distribution",
)
async def calculate_nutrition_profile(biometrics: UserBiometrics):
    """Calculates clinically validated Basal Metabolic Rate (BMR),

    Total Daily Energy Expenditure (TDEE), target caloric intake, and
    macronutrient partitioning (Protein, Carbs, Fats, Fiber, Water).
    """
    try:
        breakdown = TDEECalculator.calculate_personalized_macros(biometrics)
        return breakdown
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error computing nutritional profile: {str(e)}",
        )
