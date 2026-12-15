from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    age: int
    language: str
    salary: float

    def __post_init__(self):
        if self.age <=0:
            raise ValueError("Age must be greater than zero")

        if self.salary <= 0:
            raise ValueError("Salary must be greater than zero")

    def is_python_developer(self) -> bool:
        return self.language.strip().lower() == "python"
