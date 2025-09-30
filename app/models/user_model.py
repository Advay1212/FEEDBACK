from pydantic import BaseModel, Field
from typing import Optional

class UserBase(BaseModel):
    """Base model with common user fields."""
    name: str = Field(..., min_length=2, max_length=50, description="User's name")
    email: str = Field(..., description="User's email")

class UserCreate(UserBase):
    """Model used for creating new user."""
    pass

class UserUpdate(BaseModel):
    """Model used for updating user."""
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[str] = None

class UserRead(UserBase):
    """Model used for returning user to client."""
    id: str