from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.utils.jwt import decode_access_token
from app.repository.auth import AuthRepository



oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/login")

auth_repository = AuthRepository()

def get_current_user(token: str = Depends(oauth2_scheme),db: Session = Depends(get_db)):

    payload = decode_access_token(token)


    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )


    email = payload.get("sub")


    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token data"
        )


    user = auth_repository.get_user_by_email(
        db,
        email
    )


    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )


    return user