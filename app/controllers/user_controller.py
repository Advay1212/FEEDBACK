from fastapi import APIRouter, HTTPException
from typing import List
from app.models.user_model import UserCreate, UserUpdate, UserRead
from app.utils.logs_utils import app_logger
import uuid

router = APIRouter()

# In-memory storage since no database
users_db = {}

@router.post("/users/", response_model=UserRead)
async def create_user(user: UserCreate):
    user_id = str(uuid.uuid4())
    user_data = user.dict()
    user_data["id"] = user_id
    users_db[user_id] = user_data
    app_logger.info(f"User created: {user_id}")
    return UserRead(**user_data)

@router.get("/users/", response_model=List[UserRead])
async def get_all_users():
    return [UserRead(**user) for user in users_db.values()]

@router.get("/users/{user_id}", response_model=UserRead)
async def get_user(user_id: str):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return UserRead(**users_db[user_id])

@router.put("/users/{user_id}", response_model=UserRead)
async def update_user(user_id: str, user_update: UserUpdate):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    user_data = users_db[user_id].copy()
    update_data = user_update.dict(exclude_unset=True)
    user_data.update(update_data)
    users_db[user_id] = user_data
    return UserRead(**user_data)

@router.delete("/users/{user_id}")
async def delete_user(user_id: str):
    if user_id not in users_db:
        app_logger.warning(f"Attempt to delete non-existent user: {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[user_id]
    app_logger.info(f"User deleted: {user_id}")
    return {"message": "User deleted successfully"}