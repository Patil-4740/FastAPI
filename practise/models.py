from sqlalchemy import Column,String, Integer,Float, ForeignKey
from database import base
from sqlalchemy.orm import relationship


class Department(base):
    __tablename__ = 'department'

    id=Column(Integer, primary_key=True, index=True)
    department_name=Column(String(100),nullable=False)
    students=relationship("Student",back_populates="department")


class Student(base):
    __tablename__ = 'student'

    id=Column(Integer,primary_key=True, index=True)
    name=Column(String(100),nullable=False)
    rollno=Column(Integer,nullable=False)
    marks=Column(Float,nullable=False)
    result=Column(String(50), nullable=False)
    department_id=Column(Integer,ForeignKey('department.id'))

    department=relationship("Department", back_populates='students')

