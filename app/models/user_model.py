from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    """Base model with common user fields."""
    name: str = Field(..., min_length=2, max_length=50, description="User's name")
    email: EmailStr = Field(..., description="User's email")

class UserCreate(UserBase):
    """Model used for creating new user."""
    password: str = Field(..., min_length=6, description="User's password")

class UserLogin(BaseModel):
    """Model for user login."""
    email: EmailStr
    password: str

class UserUpdate(BaseModel):
    """Model used for updating user."""
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None

class UserRead(UserBase):
    """Model used for returning user to client."""
    id: str
    created_at: datetime
    updated_at: datetime