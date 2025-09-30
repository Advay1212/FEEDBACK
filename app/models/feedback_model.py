from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class FeedbackBase(BaseModel):
    """Base model with common feedback fields."""
    name: str = Field(..., min_length=2, max_length=50, description="Submitter's name")
    message: str = Field(..., min_length=10, max_length=500, description="The feedback content")
    rating: int = Field(..., ge=1, le=5, description="Rating from 1 to 5")

class FeedbackCreate(FeedbackBase):
    """Model used for creating new feedback (request body)."""
    pass

class FeedbackRead(FeedbackBase):
    """Model used for returning feedback to the client (response body)."""
    id: str
    timestamp: datetime

    class Config:
        from_attributes = True # Allows creating model from ORM objects


