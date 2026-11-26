from pydantic import BaseModel,Field,EmailStr

#How the input and output look like(request and response validation)
#Users creation 
class UserRegister(BaseModel):
    name:str=Field(min_length=3,max_length=50)
    email:EmailStr=Field(min_length=12)
    password:str
    role:str
    is_active:bool=True
    

#Users Update 

class UserUpdate(BaseModel):
    name:str|None=None
    email:EmailStr|None=None 
    hashed_password:str|None=None
    is_active:bool|None=None 

#Users Response    

class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    is_active:bool

    class Config:
        from_attributes = True
    