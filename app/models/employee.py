from sqlalchemy import Column, Integer, String, Numeric, PrimaryKeyConstraint, Boolean
from app.database.database import Base 

#Exactly the table stcuture we represent here 


class Employee(Base):

    __tablename__="employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    salary = Column(Numeric(10,2))
    department = Column(String(100))
    email_address = Column(String(100), unique=True)
    phone_number = Column(String(20))
    status = Column(Boolean, default=True)
    employee_type = Column(String(50), default="Full-Time")