from sqlalchemy.orm import Session
from app import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_payments(db: Session, skip: int = 0, limit: int = 100):
    payments = db.query(models.Payment).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(payments)} payments")
    return payments


def get_payment(db: Session, customer_number: int, check_number: str):
    payment = db.query(models.Payment).filter(
        models.Payment.customerNumber == customer_number,
        models.Payment.checkNumber == check_number
    ).first()
    if payment:
        logger.info(f"Payment found: {customer_number} / {check_number}")
    else:
        logger.warning(f"Payment not found: {customer_number} / {check_number}")
    return payment


def create_payment(db: Session, payment: schemas.PaymentCreate):
    db_payment = models.Payment(**payment.model_dump())
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    logger.info(f"Payment created: {db_payment.customerNumber} / {db_payment.checkNumber}")
    return db_payment


def update_payment(db: Session, customer_number: int, check_number: str, payment_update: schemas.PaymentUpdate):
    db_payment = db.query(models.Payment).filter(
        models.Payment.customerNumber == customer_number,
        models.Payment.checkNumber == check_number
    ).first()
    if not db_payment:
        logger.warning(f"Payment not found for update: {customer_number} / {check_number}")
        return None
    update_data = payment_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_payment, key, value)
    db.commit()
    db.refresh(db_payment)
    logger.info(f"Payment updated: {customer_number} / {check_number}")
    return db_payment


def delete_payment(db: Session, customer_number: int, check_number: str):
    db_payment = db.query(models.Payment).filter(
        models.Payment.customerNumber == customer_number,
        models.Payment.checkNumber == check_number
    ).first()
    if not db_payment:
        logger.warning(f"Payment not found for deletion: {customer_number} / {check_number}")
        return False
    db.delete(db_payment)
    db.commit()
    logger.info(f"Payment deleted: {customer_number} / {check_number}")
    return True
