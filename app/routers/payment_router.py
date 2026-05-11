from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas, database
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/payments/", response_model=List[schemas.PaymentOut], tags=["payments"])
def read_payments(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    logger.info(f"GET /payments/ with skip={skip}, limit={limit}")
    payments = crud.get_payments(db, skip=skip, limit=limit)
    logger.info(f"GET /payments/ returned {len(payments)} payments")
    return payments

@router.get("/payments/{customer_number}/{check_number}", response_model=schemas.PaymentOut, tags=["payments"])
def read_payment(customer_number: int, check_number: str, db: Session = Depends(database.get_db)):
    logger.info(f"GET /payments/{customer_number}/{check_number}")
    payment = crud.get_payment(db, customer_number=customer_number, check_number=check_number)
    if payment is None:
        logger.error(f"Payment not found: {customer_number} / {check_number}")
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment

@router.post("/payments/", response_model=schemas.PaymentOut, tags=["payments"])
def create_payment(payment: schemas.PaymentCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /payments/")
    return crud.create_payment(db=db, payment=payment)

@router.put("/payments/{customer_number}/{check_number}", response_model=schemas.PaymentOut, tags=["payments"])
def update_payment(customer_number: int, check_number: str, payment: schemas.PaymentUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /payments/{customer_number}/{check_number}")
    updated = crud.update_payment(db, customer_number=customer_number, check_number=check_number, payment_update=payment)
    if updated is None:
        logger.error(f"Payment not found for update: {customer_number} / {check_number}")
        raise HTTPException(status_code=404, detail="Payment not found")
    return updated

@router.delete("/payments/{customer_number}/{check_number}", tags=["payments"])
def delete_payment(customer_number: int, check_number: str, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /payments/{customer_number}/{check_number}")
    success = crud.delete_payment(db, customer_number=customer_number, check_number=check_number)
    if not success:
        logger.error(f"Payment not found for deletion: {customer_number} / {check_number}")
        raise HTTPException(status_code=404, detail="Payment not found")
    logger.info(f"DELETE /payments/{customer_number}/{check_number} succeeded")
    return {"message": "Payment deleted successfully"}
