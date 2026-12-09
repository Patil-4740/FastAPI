from fastapi import FastAPI
from database import engine, Base, SessionLocal
from models import Employee
from schemas import EmployeeCreate


app=FastAPI()

Base.metadata.create_all(bind=engine)

@app.get('/employee/')
def show_emp():
    db=SessionLocal()

    employees=db.query(Employee).all()
    db.close()
    return employees

@app.post('/employee/')
def create_emp(employee:EmployeeCreate):
    db=SessionLocal()

    new_employee=Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        salary=employee.salary
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    db.close()

    return {
        'msg':'Employee created successfully..',
        'data':new_employee
    }

# #GetById
@app.get('/employee/{id}')
def get_by_id(id:int):
    db=SessionLocal()

    employee=db.query(Employee).filter(Employee.id==id).first()

    if employee is None:
        return {'msg':'Employee not found..'}
    else:
        return employee

@app.delete('/employee/{id}')
def delete_emp(id:int):
    db=SessionLocal()

    employee=db.query(Employee).filter(Employee.id==id).first()
    if employee is None:
        return {'msg':'Employee Not found..'}

    db.delete(employee)
    db.commit()

    return {'msg':'Employee Deleted successfully..'}

# put employee
@app.put('/employee/{id}')
def put_emp(id:int,employee_data:EmployeeCreate):
    db=SessionLocal()

    employee=db.query(Employee).filter(Employee.id==id).first()
    if employee is None:
        return {'msg':'Employee not found..'}

    employee.name=employee_data.name
    employee.email=employee_data.email
    employee.department=employee_data.department
    employee.salary=employee_data.salary

    db.commit()
    db.refresh(employee)

    return {
        'msg':'Employee updated successfully..',
        'id':employee.id,
        'name':employee.name,
        'department':employee.department,
        'salary':employee.salary
    }

# Emp patch :
@app.patch('/employee/{id}')
def patch_emp(id:int, employees_data:EmployeeCreate):
    db=SessionLocal()

    employee=db.query(Employee).filter(Employee.id==id).first()
    if employee is None:
        return {'msg':'Employee not found..'}

    update_data=employees_data.model_dump(exclude_defaults=True)
    for key, value in update_data.items():
        setattr(employee, key, value)

    employee.name=employees_data.name
    employee.email=employees_data.email
    employee.department=employees_data.department
    employee.salary=employees_data.salary

    db.commit()
    db.refresh(employee)

    return {
        'msg':'Employee partial updated successfully..',
        'id':employee.id,
        'name':employee.name,
        'email':employee.email,
        'department':employee.department,
        'salary':employee.salary
    }
