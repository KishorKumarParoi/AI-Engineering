import pytest
from app.ml.tdee_calculator import (
    TDEECalculator,
    UserBiometrics,
    Gender,
    ActivityLevel,
    FitnessGoal,
)


def test_mifflin_st_jeor_male():
    bio = UserBiometrics(
        weight_kg=80.0,
        height_cm=180.0,
        age=30,
        gender=Gender.MALE,
        activity_level=ActivityLevel.MODERATE,
        goal=FitnessGoal.FAT_LOSS_MODERATE,
    )
    # BMR = (10 * 80) + (6.25 * 180) - (5 * 30) + 5 = 800 + 1125 - 150 + 5 = 1780
    bmr = TDEECalculator.calculate_bmr(bio)
    assert bmr == 1780.0

    macros = TDEECalculator.calculate_personalized_macros(bio)
    assert macros.bmr == 1780
    assert macros.tdee == int(1780 * 1.55)  # 2759
    assert macros.protein_g == round(80.0 * 2.2, 1)  # 176g
    assert macros.calories < macros.tdee  # Deficit confirmed


def test_katch_mcardle_body_fat():
    bio = UserBiometrics(
        weight_kg=80.0,
        height_cm=180.0,
        age=25,
        gender=Gender.MALE,
        body_fat_percentage=15.0,  # LBM = 80 * 0.85 = 68.0 kg
        activity_level=ActivityLevel.SEDENTARY,
        goal=FitnessGoal.MAINTENANCE,
    )
    # BMR = 370 + (21.6 * 68) = 370 + 1468.8 = 1838.8
    bmr = TDEECalculator.calculate_bmr(bio)
    assert pytest.approx(bmr, 0.1) == 1838.8
