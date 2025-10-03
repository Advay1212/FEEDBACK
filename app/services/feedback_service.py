from app.dao import feedback_dao
from app.models import feedback_model

def create_feedback(feedback_data: feedback_model.FeedbackCreate) -> feedback_model.FeedbackInDB:
    """
    Core business logic for creating feedback.
    - Calls the DAO to save the feedback.
    """
    # Call the DAO layer to persist the data (DAO handles ID and timestamp)
    return feedback_dao.save_feedback(feedback_data)


def get_all_feedback():
    """
    Business logic to retrieve all feedback.
    - Calls the DAO to get all feedback entries.
    - Sorts the feedback by timestamp in descending order (newest first).
    """
    feedback_list = feedback_dao.get_all_feedback()
    # Sort by timestamp, newest first
    return sorted(feedback_list, key=lambda f: f.timestamp, reverse=True)
