# from fastapi import FastAPI


# app=FastAPI()

# @app.get("/")
# def home():
#     return {"msg":"Learn to Fast API"}

# @app.get("/users")
# def get_user():
#     return {
#         "users":(
#             {"id":101,"name":"swapnil"},
#             {"id":102,"name":"krishna"}
#         )
#     }

# @app.post("/users/")
# def create_user():
#     return {
#         "msg":"User created successfully.."
#     }

# # -----------------------------path parameter---------------------------------------------------------

# @app.get("/users/{user_id}/{name}")
# def get_user(user_id:int,name:str):
#     return {
#         "msg":"Welcome to swapnil",
#         "user_id":user_id,
#         "name":name
#     }

# # --------------------------Query parameter------------------------------------------------------------
# # http://127.0.0.1:8000/query?name=swapnil&rollno=41&salary=1500 

# @app.get("/query")
# def multiple_query(name:str,rollno:int,salary:float):
#     return {
#         "msg":"Student Records",
#         "name":name,
#         "rollno":rollno,
#         "salary":salary
#     }

# ------------------------Pydantic model-------------------------------------------------------

# from fastapi import FastAPI
# from pydantic import BaseModel

# app=FastAPI()

# class Student(BaseModel):
#     name:str
#     salary:float
#     id:int

# @app.post("/student/")
# def create_student(user:Student):
#     return {
#         "msg":"student created successfully..",
#         "data":user
#     }


# ---------------------------Response Models and Status Codes-----------------------------------------

from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Employee(BaseModel):
    name:str 
    email:str 
    age:int

@app.get("/employee/", response_model=Employee)
def get_emp():
    return {
        "name":"Swapnil",
        "email":"swapnil@gmail.com",
        "age":21
    }

