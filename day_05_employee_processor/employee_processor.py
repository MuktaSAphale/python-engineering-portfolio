from functools import wraps
from typing import Any
from collections.abc import Iterator

employees = [
    {"name": "John", "age": 25, "language": "Python", "salary": 50000},
    {"name": "Sarah", "age": 17, "language": "C#", "salary": 30000},
    {"name": "David", "age": 35, "language": "Python", "salary": 65000},
    {"name": "Emma", "age": 28, "language": "Java", "salary": 45000},
    {"name": "Michael", "age": 42, "language": "C#", "salary": 70000}
]

def log_execution(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Employee processing starting")
        result = function(*args, **kwargs)
        print("Employee processing ended")
        return result

    return wrapper

def get_python_developers(employees: list[dict[str, Any]]) -> Iterator[dict[str, Any]]:
    for employee in employees:
        if employee["language"] == "Python":
            yield employee

@log_execution
def process_employees():
    print("Employee Names")
    employee_names = [employee["name"] for employee in employees if employee["age"] >=18]
    print(employee_names)
    print("===============")

    print("Employee Salaries")
    employee_salaries = {employee["name"]: employee["salary"] for employee in employees}
    print(employee_salaries)
    print("===============")

    print("Employee Sorted by Salaries")
    sorted_employees = sorted(employees, key=lambda employee: employee["salary"], reverse=True)
    print(sorted_employees)
    print("===============")

    print("All Python Developers")
    for employee in get_python_developers(employees):
        print(employee["name"])
    print("===============")

process_employees()

