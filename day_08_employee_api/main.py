from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Engineering Employee API")

class Employee(BaseModel):
    name: str = Field(min_length=2)
    language: str = Field(min_length=2)

employees = [
    {"name": "John", "language": "Python"},
    {"name": "Sarah", "language": "C#"},
    {"name": "David", "language": "Python"}
]

@app.get("/")
def home():
    return {"message": "Welcome to the Engineering Employee API"}


@app.get("/employees", response_model=list[Employee])
def get_employees():
    return employees

@app.post("/employees", response_model=Employee, status_code=201)
def add_employee(employee: Employee):
    employees.append(employee.model_dump())
    return employee