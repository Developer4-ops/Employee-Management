from fastapi import APIRouter,Depends,Query
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
    EmployeeListResponse
)
from app.database.database import get_db
from sqlalchemy.orm import Session
from app.services.employee import EmployeeService
from app.dependencies.auth import get_current_user
from app.dependencies.permissions import require_role
from app.models.users import User

#this will be registered in the main.py file later 

router=APIRouter()
#service layer registered here 
employee_service = EmployeeService()

#CRUD operations 
#Get All Employees

@router.get("/employees", response_model=EmployeeListResponse)
def get_all_employees(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    search: str | None = None,

    department: str | None = None,
    status: bool | None = None,

    sort_by: str = "id",
    order: str = "asc",

    db: Session = Depends(get_db)
    ):

    return employee_service.get_all_employees(
    db,
    page,
    limit,
    search,
    department,
    status,
    sort_by,
    order
    )

#Get employee by ID
@router.get("/employees/{employee_id}",response_model=EmployeeResponse)
def get_employee_by_id(employee_id:int,db:Session=Depends(get_db)):

    return employee_service.get_employee_by_id(
        db,
        employee_id
    )
    
#Create an employee 
@router.post("/employees",response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate,db: Session = Depends(get_db)):

    return employee_service.create_employee(
        db,
        employee
    )

#Replace an employee
@router.put("/employees/{employee_id}",response_model=EmployeeResponse)
def replace_employee(employee_id:int,employee:EmployeeCreate,db:Session=Depends(get_db)):
    return employee_service.replace_employee(
        employee_id,
        db,
        employee
    )

#Update employee
@router.patch("/employees/{employee_id}",response_model=EmployeeResponse)
def update_employee(employee_id:int,employee: EmployeeUpdate,db: Session = Depends(get_db)):

    return employee_service.update_employee(
        employee_id,
        db,
        employee,
    )                        

@router.delete("/employees/{employee_id}")
def delete_employee(employee_id: int,db: Session = Depends(get_db),current_user:User=Depends(
        require_role("admin"))):

    return employee_service.delete_employee(
        db,
        employee_id
    )
