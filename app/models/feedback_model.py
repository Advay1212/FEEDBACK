from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class FeedbackBase(BaseModel):
    """Base model with common feedback fields."""
    name: str = Field(..., min_length=2, max_length=50, description="Submitter's name")
    email: str = Field(..., description="Submitter's email")
    message: str = Field(..., min_length=1, max_length=500, description="The feedback content")

class FeedbackCreate(FeedbackBase):
    """Model used for creating new feedback (request body)."""
    pass

class FeedbackRead(FeedbackBase):
    """Model used for returning feedback to the client (response body)."""
    id: str
    timestamp: datetime

    class Config:
        from_attributes = True # Allows creating model from ORM objects

class FeedbackInDB(FeedbackBase):
    """Model used for database storage."""
    id: str
    timestamp: datetime


