# app/utils/time_utils.py
from datetime import datetime

def get_current_ist_time() -> datetime:
    """
    Returns the current time.
    """
    return datetime.now()
