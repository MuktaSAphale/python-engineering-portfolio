from employee import Employee
from employee_manager import EmployeeManager

manager = EmployeeManager()

try:
    employee1 = Employee("John", 30, "Python", 60000)
    employee2 = Employee("Sarah", 25, "C#", 50000)
    employee3 = Employee("David", 35, "Python", 75000)

    manager.add_employee(employee1)
    manager.add_employee(employee2)
    manager.add_employee(employee3)

except ValueError as error:
    print("Exception:", error)


print("All Employees")
print(manager.get_all_employees())
print("========================")

print("All Python Developers")
print(manager.get_python_developers())
print("========================")

print("All Employees Sorted by Salaries")
print(manager.get_employees_sorted_by_salary())
print("========================")

print("Find Sarah")
print(manager.find_employee("Sarah"))


