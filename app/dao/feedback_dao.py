from app.models.feedback_model import FeedbackCreate
from app.utils.time_utils import get_current_timestamp
import uuid

class FeedbackDAO:
    def __init__(self):
        self.feedback_storage = []
    
    def save_feedback(self, feedback: FeedbackCreate):
        feedback_dict = feedback.dict()
        feedback_dict["id"] = str(uuid.uuid4())
        feedback_dict["timestamp"] = get_current_timestamp()
        self.feedback_storage.append(feedback_dict)
        return feedback_dict
    
    def get_all_feedback(self):
        return self.feedback_storage