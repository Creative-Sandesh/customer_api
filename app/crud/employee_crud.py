from sqlalchemy.orm import Session
from app import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_employees(db: Session, skip: int = 0, limit: int = 100):
    employees = db.query(models.Employee).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(employees)} employees")
    return employees


def get_employee(db: Session, employee_number: int):
    employee = db.query(models.Employee).filter(models.Employee.employeeNumber == employee_number).first()
    if employee:
        logger.info(f"Employee found: {employee_number}")
    else:
        logger.warning(f"Employee not found: {employee_number}")
    return employee


def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = models.Employee(**employee.model_dump())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    logger.info(f"Employee created: {db_employee.employeeNumber}")
    return db_employee


def update_employee(db: Session, employee_number: int, employee_update: schemas.EmployeeUpdate):
    db_employee = db.query(models.Employee).filter(models.Employee.employeeNumber == employee_number).first()
    if not db_employee:
        logger.warning(f"Employee not found for update: {employee_number}")
        return None
    update_data = employee_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_employee, key, value)
    db.commit()
    db.refresh(db_employee)
    logger.info(f"Employee updated: {employee_number}")
    return db_employee


def delete_employee(db: Session, employee_number: int):
    db_employee = db.query(models.Employee).filter(models.Employee.employeeNumber == employee_number).first()
    if not db_employee:
        logger.warning(f"Employee not found for deletion: {employee_number}")
        return False
    db.delete(db_employee)
    db.commit()
    logger.info(f"Employee deleted: {employee_number}")
    return True
