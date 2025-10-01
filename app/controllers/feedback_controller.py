from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.services import feedback_service
from app.models import feedback_model

# Create a router for feedback endpoints
router = APIRouter(
    prefix="/feedback",
    tags=["Feedback"]
)

@router.post("/", response_model=feedback_model.FeedbackRead, status_code=201)
def submit_feedback(feedback: feedback_model.FeedbackCreate):
    """
    Endpoint to receive and store new user feedback.
    - Validates the incoming feedback data.
    - Passes the data to the service layer for processing.
    - Returns the created feedback entry.
    """
    try:
        return feedback_service.create_feedback(feedback)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[feedback_model.FeedbackRead])
def get_all_feedback():
    """
    Endpoint to retrieve all submitted feedback entries.
    - Calls the service layer to get the feedback list.
    - Returns a list of all feedback, sorted from newest to oldest.
    """
    return feedback_service.get_all_feedback()
