from employee import Employee

class EmployeeManager:
    
    def __init__(self):
        self.employees: list[Employee] = []

    def add_employee(self, employee: Employee) -> None:
        self.employees.append(employee)

    def get_all_employees(self) -> list[Employee]:
        return self.employees

    def find_employee(self, name: str) -> Employee | None:
        for employee in self.employees:
            if employee.name.casefold() == name.casefold():
                return employee
        return None

    def get_python_developers(self) -> list[Employee]:
        return [
            employee 
            for employee in self.employees 
            if employee.is_python_developer()
            ]

    def get_employees_sorted_by_salary(self) -> list[Employee]:
        return sorted(
            self.employees, 
            key=lambda employee: employee.salary, 
            reverse = True
            )
