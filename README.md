Q1. What are HTTP methods in FastAPI?
    <-HTTP methods define the type of operation performed on an API resource, such as GET, POST, PUT, PATCH and DELETE.

Q3. How do you create a GET API in FastAPI?
    <-We use the @app.get() decorator to create a GET endpoint.

Q4. What is Uvicorn?
    <-Uvicorn is an ASGI server used to run FastAPI applications.

Q. What are Path Parameters?
   <-Path parameters are variables passed directly inside the URL path to identify a particular resource.

Example:
http://127.0.0.1:8000/users/5

/users/ is the endpoint.
5 is the parameter.
user_id identifies a particular user.

Q. What are Query Parameters?
   <-Query parameters are values passed after the ? symbol in a URL.

They are commonly used for filtering, searching, sorting and pagination.

Example:
http://127.0.0.1:8000/users?name=Swapnil&age=25

Here:
- name=Swapnil is a query parameter.
- age=25 is another query parameter.
- & separates multiple query parameters.

Topic 4: Request Body and Pydantic Models

1. What is a Request Body?
A request body is the data sent by the client to the server through an HTTP request.

2. What is Pydantic?
Pydantic is a Python library used for data validation and data parsing.

Features:
1. Validates incoming data.
2. Checks data types.
3. Provides automatic error responses.
4. Defines data structures using Python classes.
5. Supports required and optional fields.

Topic 5: Data Validation in FastAPI
1. What is Data Validation?
Data validation means checking whether the data received from the client is correct according to predefined rules.

For example:
- Name should not be empty.
- Email should have a valid email format.
- Age should be greater than or equal to 18.
- Salary should not be negative.
In FastAPI, we use Pydantic for data validation.

2. Field() in Pydantic
Field() is used to define additional validation rules for model fields.

Ex:-
from pydantic import BaseModel, Field

class Employee(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(ge=18, le=60)
    salary: float = Field(gt=0)

Topic 6: Response Models and Status Codes

1. What is a Response Model?
A Response Model defines the structure and data types of the response returned by an API.

In FastAPI, we use response_model to define the expected response structure.

Why do we use Response Models?
1. To define the response structure.
2. To validate response data.
3. To filter unwanted fields.
4. To generate accurate API documentation.

Topic 8: SQLite Database Integration using SQLAlchemy

1. What is SQLAlchemy?
SQLAlchemy is a Python SQL toolkit and Object Relational Mapper (ORM).

It allows us to interact with databases using Python classes and objects instead of writing SQL queries for every operation.

Main features:
1. Database connectivity.
2. ORM support.
3. Create, Read, Update and Delete operations.
4. Relationship management between tables.
5. Database query execution.

