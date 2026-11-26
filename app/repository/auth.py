from sqlalchemy.orm import Session
from app.models.users import User


class AuthRepository:


    def get_user_by_email(self,db: Session,user_email: str):

        return db.query(User).filter(
            User.email == user_email
        ).first()
    