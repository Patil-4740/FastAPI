from sqlalchemy import Column, String, Integer, Float
from database import Base

class Employee(Base):

    __tablename__ = 'employeeS'

    id=Column(Integer,primary_key=True, index=True)
    name=Column(String(100),nullable=False)
    email=Column(String(50),unique=True, nullable=False)
    department=Column(String(100), nullable=False)
    salary=Column(Float, nullable=False)

