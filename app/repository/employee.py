from sqlalchemy.orm import Session
from app.models.employee import Employee
from sqlalchemy import or_,asc, desc


class EmployeeRepository:

    def create_employee(self, db: Session, employee: Employee):
        db.add(employee)
        db.commit()
        db.refresh(employee)

        return employee      

    def update_employee(
        self,db: Session,employee: Employee):
        db.commit()
        db.refresh(employee)

        return employee
    def get_all_employees(
    self,
    db: Session,
    offset: int,
    limit: int,
    search: str | None,
    department: str | None,
    status: bool | None,
    sort_by: str,
    order: str
    ):

    # Start building the query
        query = db.query(Employee)

        # Search by name or email
        if search:
            query = query.filter(
                or_(
                    Employee.name.ilike(f"%{search}%"),
                    Employee.email_address.ilike(f"%{search}%")
                )
            )

        # Filter by department
        if department:
            query = query.filter(
                Employee.department == department
            )

        # Filter by status
        if status is not None:
            query = query.filter(
                Employee.status == status
            )

        # Allowed sorting fields
        allowed_sort_fields = {
            "id": Employee.id,
            "name": Employee.name,
            "salary": Employee.salary,
            "department": Employee.department
        }

        # Default sorting field is id
        sort_column = allowed_sort_fields.get(
            sort_by,
            Employee.id
        )

        # Ascending or Descending order
        if order.lower() == "desc":
            query = query.order_by(desc(sort_column))
        else:
            query = query.order_by(asc(sort_column))

        # Count after applying search and filters
        total = query.count()

        # Pagination
        employees = (
            query
            .offset(offset)
            .limit(limit)
            .all()
        )

        return employees, total
    
    def get_employee_by_id(self,db: Session,employee_id: int):
        return db.query(Employee).filter(
            Employee.id == employee_id
        ).first()
    def replace_employee(self,db:Session,employee:Employee):
        db.commit()
        db.refresh(employee)

        return employee 
    def delete_employee(self,db: Session,employee: Employee):

        db.delete(employee)
        db.commit()


