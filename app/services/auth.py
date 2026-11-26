from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.repository.auth import AuthRepository
from app.schemas.auth import LoginResponse

from app.utils.security import verify_password
from app.utils.jwt import create_access_token


class LoginService:

    def __init__(self):
        self.repository = AuthRepository()


    def login_user(
        self,
        db: Session,
        form_data: OAuth2PasswordRequestForm
    ):

        user = self.repository.get_user_by_email(
            db,
            form_data.username
        )

        if not user:

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )


        if not verify_password(
            form_data.password,
            user.hashed_password
        ):

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )


        access_token = create_access_token(
            {
                "sub": user.email,
                "role": user.role
            }
        )


        return LoginResponse(
            access_token=access_token,
            token_type="bearer"
        )