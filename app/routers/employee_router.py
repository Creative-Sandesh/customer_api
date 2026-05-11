from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas, database
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/employees/", response_model=List[schemas.EmployeeOut], tags=["employees"])
def read_employees(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    logger.info(f"GET /employees/ with skip={skip}, limit={limit}")
    employees = crud.get_employees(db, skip=skip, limit=limit)
    logger.info(f"GET /employees/ returned {len(employees)} employees")
    return employees

@router.get("/employees/{employee_number}", response_model=schemas.EmployeeOut, tags=["employees"])
def read_employee(employee_number: int, db: Session = Depends(database.get_db)):
    logger.info(f"GET /employees/{employee_number}")
    employee = crud.get_employee(db, employee_number=employee_number)
    if employee is None:
        logger.error(f"Employee not found: {employee_number}")
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

@router.post("/employees/", response_model=schemas.EmployeeOut, tags=["employees"])
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /employees/")
    return crud.create_employee(db=db, employee=employee)

@router.put("/employees/{employee_number}", response_model=schemas.EmployeeOut, tags=["employees"])
def update_employee(employee_number: int, employee: schemas.EmployeeUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /employees/{employee_number}")
    updated = crud.update_employee(db, employee_number=employee_number, employee_update=employee)
    if updated is None:
        logger.error(f"Employee not found for update: {employee_number}")
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated

@router.delete("/employees/{employee_number}", tags=["employees"])
def delete_employee(employee_number: int, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /employees/{employee_number}")
    success = crud.delete_employee(db, employee_number=employee_number)
    if not success:
        logger.error(f"Employee not found for deletion: {employee_number}")
        raise HTTPException(status_code=404, detail="Employee not found")
    logger.info(f"DELETE /employees/{employee_number} succeeded")
    return {"message": "Employee deleted successfully"}
