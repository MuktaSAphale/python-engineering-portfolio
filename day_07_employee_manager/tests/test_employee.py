import pytest
from employee import Employee

def test_python_developer():
    # Arrange
    employee = Employee("John", 30, "Python", 60000)

    # Act
    result = employee.is_python_developer()

    # Assert
    assert result is True

def test_non_python_developer():
    employee = Employee("Sarah", 25, "C#", 50000)

    assert employee.is_python_developer() is False

def test_employee_rejects_negative_age():
    with pytest.raises(ValueError):
        Employee("John", -5, "Python", 60000)