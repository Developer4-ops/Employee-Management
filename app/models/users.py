from sqlalchemy import Column, Integer, String, PrimaryKeyConstraint, Boolean
from app.database.database import Base 

#Exactly the table stcuture we represent here 


class User(Base):

    __tablename__="users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    hashed_password=Column(String(255), nullable=False)
    role=Column(String(50), nullable=False, default="employee")
    is_active = Column(Boolean, default=True)   