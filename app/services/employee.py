from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate,EmployeeUpdate
from app.repository.employee import EmployeeRepository


class EmployeeService:

    def __init__(self):
        self.repository = EmployeeRepository()

    def create_employee(self,db: Session,employee_data: EmployeeCreate):

        employee = Employee(
            name=employee_data.name,
            department=employee_data.department,
            salary=employee_data.salary,
            email_address=employee_data.email_address,
            phone_number=employee_data.phone_number,
            status=employee_data.status,
            employee_type=employee_data.employee_type
        )

        created_employee = self.repository.create_employee(
            db,
            employee
        )

        return created_employee    
    #Update employee
    def update_employee(self,employee_id: int,db: Session,employee: EmployeeUpdate):

        existing_employee = self.repository.get_employee_by_id(
            db,
            employee_id
        )

        if employee.name is not None:
            existing_employee.name = employee.name

        if employee.department is not None:
            existing_employee.department = employee.department

        if employee.salary is not None:
            existing_employee.salary = employee.salary

        if employee.status is not None:
            existing_employee.status = employee.status

        updated_employee = self.repository.update_employee(
            db,
            existing_employee
        )
        return updated_employee
    #Replace Employee
    def replace_employee(self,employee_id: int,db: Session,employee: EmployeeCreate):

        existing_employee = self.repository.get_employee_by_id(
            db,
            employee_id
        )

        existing_employee.name = employee.name
        existing_employee.department = employee.department
        existing_employee.salary = employee.salary
        existing_employee.email_address = employee.email_address
        existing_employee.phone_number = employee.phone_number
        existing_employee.status = employee.status
        existing_employee.employee_type = employee.employee_type
        updated_employee = self.repository.replace_employee(
            db,
            existing_employee
        )
        return updated_employee    
    def get_all_employees(
        self,
        db: Session,
        page: int,
        limit: int,
        search: str | None,
        department: str | None,
        status: bool | None,
        sort_by: str,
        order: str
    ):
            
        offset = (page - 1) * limit
    
        employees,total = self.repository.get_all_employees(
            db,
            offset,
            limit,
            search,
            department,
            status,
            sort_by,
            order
        )


        total_pages = (total + limit - 1) // limit


        return {
            "employees": employees,
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": total_pages
        }
    
    def get_employee_by_id(self,db: Session,employee_id:int):

        employee = self.repository.get_employee_by_id(
            db,
            employee_id
        )
        return employee
    from fastapi import HTTPException

    def delete_employee(self,db: Session,employee_id: int):

        employee = self.repository.get_employee_by_id(
            db,
            employee_id
        )

        self.repository.delete_employee(
            db,
            employee
        )

        return {
            "message": "Employee deleted successfully"
        } 