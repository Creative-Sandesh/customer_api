from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import crud, models, schemas, database
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/customers/", response_model=List[schemas.CustomerOut])
def read_customers(skip: int = 0, limit: int = 10, db: Session = Depends(database.get_db)):
    logger.info(f"GET /customers/ with skip={skip}, limit={limit}")
    customers = crud.get_customers(db, skip=skip, limit=limit)
    return customers

@router.get("/customers/{customer_id}", response_model=schemas.CustomerOut)
def read_customer(customer_id: int, db: Session = Depends(database.get_db)):
    logger.info(f"GET /customers/{customer_id}")
    db_customer = crud.get_customer(db, customer_id=customer_id)
    if db_customer is None:
        logger.error(f"Customer not found: ID {customer_id}")
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

@router.post("/customers/", response_model=schemas.CustomerOut)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /customers/")
    return crud.create_customer(db=db, customer=customer)

@router.put("/customers/{customer_id}", response_model=schemas.CustomerOut)
def update_customer(customer_id: int, customer: schemas.CustomerUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /customers/{customer_id}")
    db_customer = crud.update_customer(db, customer_id=customer_id, customer_update=customer)
    if db_customer is None:
        logger.error(f"Customer not found for update: ID {customer_id}")
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

@router.delete("/customers/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /customers/{customer_id}")
    success = crud.delete_customer(db, customer_id=customer_id)
    if not success:
        logger.error(f"Customer not found for deletion: ID {customer_id}")
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer deleted successfully"}