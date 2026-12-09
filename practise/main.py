from fastapi import FastAPI
from database import engine, base, SessionLocal
from models import Student, Department
from schemas import StudentCreate, DepartmentCreate


app=FastAPI()

base.metadata.create_all(bind=engine)

# -----------------------------------------Department API-------------------------------------------
#All Department
@app.get('/department/')
def getAll_dep():
    db=SessionLocal()

    department=db.query(Department).all()
    db.close()
    return department

#post Department 
@app.post('/department/')
def post_dep(department_data:DepartmentCreate):
    db=SessionLocal()

    new_department=Department(
        department_name=department_data.department_name
    )
    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return {
        'msg':'Department created successfully..',
        'data':new_department
    }

#Get By Id
@app.get('/department/{id}')
def get_by_id(id:int):
    db = SessionLocal()

    department=db.query(Department).filter(Department.id==id).first()
    if department is None:
        return {'msg':'Department not found..'}

    db.commit()
    db.refresh(department)

    return department

#Put
@app.put('/department/{id}')
def put_dep(id:int, department_data:DepartmentCreate):
    db=SessionLocal()

    department=db.query(Department).filter(Department.id==id).first()
    if department is None:
        return {'msg':'Department Not Found..'}

    department.department_name=department_data.department_name

    db.commit()
    db.refresh(department)
    db.close()

    return {
        'msg':'Department updated successfully..',
        'id':department.id,
        'department_name':department.department_name
    }

#Patch
@app.patch('/department/{id}')
def patch_dep(id:int, department_data:DepartmentCreate):
    db=SessionLocal()

    department=db.query(Department).filter(Department.id==id).first()
    if department is None:
        return {'msg':'Department Not Found..'}

    update_data = department_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(department, key, value)

    department.department_name=department_data.department_name

    db.commit()
    db.refresh(department)
    db.close()

    return {
        'msg':'Department updated successfully..',
        'id':department.id,
        'department_name':department.department_name
    }

#Delete
@app.delete('/department/{id}')
def delete_de(id:int):
    db=SessionLocal()

    department=db.query(Department).filter(Department.id==id).first()
    if department is None:
        return {'msg':'Department Not found..'}

    db.delete(department)
    db.refresh(department)
    db.close()

    return {
        'msg':'Department Deleted Successfully..'
    }

# --------------------------------------------Student API---------------------------------------------

#Get ALL
@app.get('/student/')
def get_stu():
    db=SessionLocal()

    student=db.query(Student).all()
    return student

@app.post('/student/')
def post_stu(student_data:StudentCreate):
    db=SessionLocal() 

    new_student=Student(
        name=student_data.name,
        rollno=student_data.rollno,
        marks=student_data.marks,
        result=student_data.result,
        department_id=student_data.department_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        'msg':'student created successfully...',
        'data':new_student
    }

#Get By Id
@app.get('/student/{id}')
def get_by_id(id:int):
    db=SessionLocal()

    student=db.query(Student).filter(Student.id==id).first()
    if student is None:
        return {'msg':'Student not found..'}

    db.commit()
    db.refresh(student)

    return student

#Delete
@app.delete('/student/{id}')
def delete_stu(id:int):
    db=SessionLocal()

    student=db.query(Student).filter(Student.id==id).first()
    if student is None:
        db.close()
        return {'msg':'Student not found..'}

    db.delete(student)
    db.commit()
    db.close()

    return {'msg':'Student Deleted Successfully..'}

#Put Department
@app.put('/student/{id}')
def put_stu(id:int,student_data:StudentCreate):
    db=SessionLocal()

    student=db.query(Student).filter(Student.id==id).first()
    if student is None:
        return {'msg':'Student Deleted Successfully..'}

    student.name=student_data.name 
    student.rollno=student_data.rollno 
    student.marks=student_data.marks 
    student.result=student_data.result
    student.department_id=student_data.department_id

    db.commit()
    db.refresh(student)

    return {
        'msg':'student updated successfully..',
        'id':student.id,
        'name':student.name,
        'rollno':student.rollno,
        'marks':student.marks,
        'result':student.result,
        'department_id':student.department_id
    }

#Patch Department
@app.patch('/student/{id}')
def patch_stu(id:int,student_data:StudentCreate):
    db=SessionLocal()

    student=db.query(Student).filter(Student.id==id).first()
    if student is None:
        return {'msg':'Student not found..'}

    update_data=student_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(student, key, value)

    student.name=student_data.name
    student.rollno=student_data.rollno
    student.marks=student_data.marks
    student.result=student_data.result 
    student.department_id=student_data.department_id

    db.commit()
    db.refresh(student)

    return {
        'msg':'Student Partial updated successfully..',
        'id':student.id,
        'name':student.name,
        'rollno':student.rollno,
        'result':student.result,
        'department_id':student.department_id,
    }
    

    
