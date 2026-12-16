
from fastapi import FastAPI

app = FastAPI(title="Employee Management API")

employees = [
    {"id": 1, "name": "John", "department": "DevOps"},
    {"id": 2, "name": "David", "department": "Cloud"},
    {"id": 3, "name": "Sarah", "department": "Development"}
]


@app.get("/")
def home():
    return {"message": "Employee Management API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/employees")
def get_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return {"message": "Employee not found"}

