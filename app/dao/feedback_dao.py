from typing import List, Dict, Any
from app.models import feedback_model
from datetime import datetime
import uuid

# In-memory database simulation
FAKE_DATABASE: List[Dict[str, Any]] = []

def save_feedback(feedback: feedback_model.FeedbackCreate) -> feedback_model.FeedbackInDB:
    """
    Saves a feedback object to the 'database'.
    """
    feedback_dict = feedback.model_dump()
    feedback_dict["id"] = str(uuid.uuid4())
    feedback_dict["timestamp"] = datetime.now()
    FAKE_DATABASE.append(feedback_dict)
    return feedback_model.FeedbackInDB(**feedback_dict)

def get_all_feedback() -> List[feedback_model.FeedbackInDB]:
    """
    Retrieves all feedback from the 'database'.
    """
    return [feedback_model.FeedbackInDB(**item) for item in FAKE_DATABASE]
