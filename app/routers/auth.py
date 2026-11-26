from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.auth import LoginResponse
from app.services.auth import LoginService

router_login = APIRouter()

login_service = LoginService()


@router_login.post("/login",response_model=LoginResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(),db: Session = Depends(get_db)):

    return login_service.login_user(
        db,
        form_data
    )