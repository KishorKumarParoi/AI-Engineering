from fastapi import APIRouter, File, UploadFile, HTTPException, status
from app.ml.food_vision import FoodVisionService, MealVisionAnalysisResult

router = APIRouter(prefix="/vision", tags=["Multimodal AI Food Recognition"])
vision_service = FoodVisionService()


@router.post(
    "/analyze",
    response_model=MealVisionAnalysisResult,
    status_code=status.HTTP_200_OK,
    summary="Analyze Food Image for Calorie and Macro Estimation",
)
async def analyze_food_image(file: UploadFile = File(...)):
    """Receives a plate/food image and returns granular calorie breakdown,

    itemized food ingredients, portion weights (grams), and macro targets.
    """
    if not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail="Uploaded file must be a valid image format (JPEG, PNG, HEIC, WebP).",
        )

    image_bytes = await file.read()
    if len(image_bytes) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded image is empty.",
        )

    try:
        result = await vision_service.analyze_food_image(
            image_bytes=image_bytes, mime_type=file.content_type
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Computer Vision inference failed: {str(e)}",
        )
