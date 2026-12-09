from pydantic import BaseModel

class DepartmentCreate(BaseModel):
    department_name:str


class StudentCreate(BaseModel):
    name:str 
    rollno:int 
    marks:float
    result:str
    department_id:int

