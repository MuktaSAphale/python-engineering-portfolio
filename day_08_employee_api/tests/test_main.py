from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the Engineering Employee API"
    }


def test_get_employees():
    response = client.get("/employees")

    assert response.status_code == 200

    employees = response.json()

    assert len(employees) == 3
    assert employees[0]["name"] == "John"

def test_add_employee():
    new_employee = {
        "name": "Mukta",
        "language": "Python"
    }

    response = client.post("/employees", json=new_employee)

    assert response.status_code == 200
    assert response.json() == new_employee

def test_add_employee_invalid_name():
    response = client.post(
        "/employees",
        json={"name": "A", "language": "Python"}
    )

    assert response.status_code == 422


def test_add_employee_missing_language():
    response = client.post(
        "/employees",
        json={"name": "Michael"}
    )

    assert response.status_code == 422