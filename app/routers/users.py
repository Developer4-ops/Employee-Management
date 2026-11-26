from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.users import (
    UserRegister,
    UserResponse
)
from app.services.users import UserService
from app.dependencies.auth import get_current_user
from app.dependencies.permissions import require_role

from app.models.users import User 


router_user = APIRouter()

user_service = UserService()



# Register new user
# Later we will protect this as admin only

@router_user.post(
    "/users",
    response_model=UserResponse
)
def user_register(user: UserRegister,db: Session = Depends(get_db)):

    return user_service.create_user(
        db,
        user
    )



# Get current logged-in user profile

@router_user.get("/users/me",response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):

    return current_user