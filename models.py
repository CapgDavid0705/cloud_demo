from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Employee(Base):
    __tablename__ = "employee"

    emp_id = Column(Integer, primary_key=True)
    emp_name = Column(String(100))
    salary = Column(Float)
    department = Column(String(50))