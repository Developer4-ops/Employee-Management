from pydantic import BaseModel


class LoginResponse(BaseModel):
    access_token: str
    token_type: str

    class Config:
        from_attributes = True