from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    emp_id: int
    emp_name: str
    salary: float
    department: str