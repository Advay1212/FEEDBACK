from app.dao.feedback_dao import FeedbackDAO
from app.models.feedback_model import FeedbackCreate

class FeedbackService:
    def __init__(self):
        self.feedback_dao = FeedbackDAO()
    
    def create_feedback(self, feedback: FeedbackCreate):
        return self.feedback_dao.save_feedback(feedback)
    
    def get_all_feedback(self):
        return self.feedback_dao.get_all_feedback()