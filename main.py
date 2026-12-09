from fastapi import FastAPI, HTTPException
from database import SessionLocal, engine
from models import Base, Employee
from schemas import EmployeeCreate

app = FastAPI(title="TiDB CRUD API")
Base.metadata.create_all(bind=engine)

@app.post("/employee")
def create_employee(emp: EmployeeCreate):
    db = SessionLocal()
    existing = db.query(Employee).filter(Employee.emp_id == emp.empid).first()
    if existing:
        raise HTTPException(status_code=400, detail="Employee already exists")
    new_emp = Employee(**emp.dict())
    db.add(new_emp)
    db.commit()
    return {"message": "Employee Created"}

@app.get("/employees")
def get_employees():
    db = SessionLocal()
    return db.query(Employee).all()

@app.get("/employee/{empid}")
def get_employee(empid:int):
    db = SessionLocal()
    emp = db.query(Employee).filter(Employee.emp_id==empid).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    return emp

@app.put("/employee/{empid}")
def update_employee(empid:int, updated_emp:EmployeeCreate):
    db = SessionLocal()
    emp = db.query(Employee).filter(Employee.emp_id==empid).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    emp.emp_name = updated_emp.empname
    emp.salary = updated_emp.salary
    emp.department = updated_emp.designation
    db.commit()
    return {"message": "Employee Updated"}

@app.delete("/employee/{empid}")
def delete_employee(empid:int):
    db = SessionLocal()
    emp = db.query(Employee).filter(Employee.emp_id==empid).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    db.delete(emp)
    db.commit()
    return {"message": "Employee Deleted"}
