from fastapi import APIRouter, HTTPException
from typing import List
from app.models.user_model import UserCreate, UserUpdate, UserRead, UserLogin
from app.dao.user_dao import UserDAO
from app.utils.logs_utils import app_logger
import traceback

router = APIRouter()

@router.post("/users/register", response_model=UserRead)
async def register_user(user: UserCreate):
    try:
        # Check if user already exists
        existing_user = UserDAO.get_user_by_email(user.email)
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        user_data = UserDAO.create_user(user.name, user.email, user.password)
        if not user_data:
            app_logger.error("UserDAO.create_user returned None")
            raise HTTPException(status_code=500, detail="Failed to create user")
        
        app_logger.info(f"User registered: {user_data['id']}")
        return UserRead(**user_data)
        
    except HTTPException:
        raise
    except Exception as e:
        app_logger.error(f"Unexpected error in register_user: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@router.post("/users/login")
async def login_user(user_login: UserLogin):
    user_data = UserDAO.get_user_by_email(user_login.email)
    if not user_data or not UserDAO.verify_password(user_login.password, user_data['password_hash']):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    app_logger.info(f"User logged in: {user_data['id']}")
    return {"message": "Login successful", "user_id": user_data['id'], "name": user_data['name']}

@router.get("/users/", response_model=List[UserRead])
async def get_all_users():
    users = UserDAO.get_all_users()
    return [UserRead(**user) for user in users]

@router.get("/users/{user_id}", response_model=UserRead)
async def get_user(user_id: str):
    user_data = UserDAO.get_user_by_id(user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    return UserRead(**user_data)

@router.put("/users/{user_id}", response_model=UserRead)
async def update_user(user_id: str, user_update: UserUpdate):
    existing_user = UserDAO.get_user_by_id(user_id)
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = user_update.dict(exclude_unset=True)
    updated_user = UserDAO.update_user(user_id, **update_data)
    if not updated_user:
        raise HTTPException(status_code=500, detail="Failed to update user")
    
    return UserRead(**updated_user)

@router.delete("/users/{user_id}")
async def delete_user(user_id: str):
    if not UserDAO.get_user_by_id(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    
    if UserDAO.delete_user(user_id):
        app_logger.info(f"User deleted: {user_id}")
        return {"message": "User deleted successfully"}
    else:
        raise HTTPException(status_code=500, detail="Failed to delete user")