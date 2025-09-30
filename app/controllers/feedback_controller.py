from fastapi import APIRouter
from app.services.feedback_service import FeedbackService
from app.models.feedback_model import FeedbackCreate
from app.utils.logs_utils import app_logger

router = APIRouter()
feedback_service = FeedbackService()

@router.post("/feedback/")
async def create_feedback(feedback: FeedbackCreate):
    result = feedback_service.create_feedback(feedback)
    app_logger.info(f"Feedback created: {result.get('id', 'unknown')}")
    return result

@router.get("/feedback/")
async def get_all_feedback():
    result = feedback_service.get_all_feedback()
    app_logger.info(f"Retrieved {len(result)} feedback entries")
    return result