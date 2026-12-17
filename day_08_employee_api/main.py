from fastapi import FastAPI

app = FastAPI(title="Engineering Employee API")

employees = [
    {"name": "John", "language": "Python"},
    {"name": "Sarah", "language": "C#"},
    {"name": "David", "language": "Python"}
]

@app.get("/")
def home():
    return {"message": "Welcome to the Engineering Employee API"}


@app.get("/employees")
def get_employees():
    return employees

@app.post("/employees")
def add_employee(employee: dict):
    employees.append(employee)
    return employee