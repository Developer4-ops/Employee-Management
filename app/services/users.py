from sqlalchemy.orm import Session
from app.models.users import User
from app.schemas.users import UserRegister,UserUpdate,UserResponse
from app.repository.users import UserRepository 
from app.utils.security import hash_password,verify_password

class UserService:
    def __init__(self):
        self.repository = UserRepository()
    def create_user(self,db: Session,user_data: UserRegister):
    
            user = User(
                name=user_data.name,
                email=user_data.email,
                hashed_password=hash_password(user_data.password),
                role=user_data.role,
                is_active=user_data.is_active
            )
    
            created_user = self.repository.create_user(
                db,
                user
            )
    
            return created_user   
    