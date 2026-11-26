from pydantic import BaseModel,Field,EmailStr
from decimal import Decimal

#How the input and output look like(request and response validation)
#Emplyee creation 
class EmployeeCreate(BaseModel):
    name:str=Field(min_length=3,max_length=50)
    department:str
    salary:Decimal=Field(gt=0)
    email_address:EmailStr
    phone_number:str
    status:bool=True
    employee_type:str="Full-Time"

#Employee Update

class EmployeeUpdate(BaseModel):
    name:str|None=None
    department:str|None=None
    salary:int|None=None 
    status:bool|None=None 

#Employee Response    

class EmployeeResponse(BaseModel):
    id:int
    name:str
    department:str
    salary:int
    email_address:EmailStr
    phone_number:str
    status:bool
    employee_type:str

    class Config:
        from_attributes = True       
#Get all employees with pagination 
class EmployeeListResponse(BaseModel):
    employees:list[EmployeeResponse]
    page:int 
    limit:int 
    total: int 
    total_pages:int
