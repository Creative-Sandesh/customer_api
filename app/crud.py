from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select
from . import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_customer(db: Session, customer_id: int):
    stmt = select(models.Customer).options(
        selectinload(models.Customer.orders).selectinload(models.Order.orderdetails),
        selectinload(models.Customer.payments)
    ).where(models.Customer.customerNumber == customer_id)
    customer = db.execute(stmt).unique().scalar_one_or_none()
    if customer:
        logger.info(f"Customer found: ID {customer_id}")
        return customer
    else:
        logger.warning(f"Customer not found: ID {customer_id}")
        return None

def get_customers(db: Session, skip: int = 0, limit: int = 10):
    customers = db.query(models.Customer).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(customers)} customers with skip={skip}, limit={limit}")
    return customers

def create_customer(db: Session, customer: schemas.CustomerCreate):
    db_customer = models.Customer(**customer.model_dump())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    logger.info(f"Customer created: ID {db_customer.customerNumber}")
    return db_customer

def update_customer(db: Session, customer_id: int, customer_update: schemas.CustomerUpdate):
    db_customer = db.query(models.Customer).filter(models.Customer.customerNumber == customer_id).first()
    if not db_customer:
        logger.warning(f"Customer not found for update: ID {customer_id}")
        return None
    update_data = customer_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_customer, key, value)
    db.commit()
    db.refresh(db_customer)
    logger.info(f"Customer updated: ID {customer_id}")
    return db_customer

def delete_customer(db: Session, customer_id: int):
    db_customer = db.query(models.Customer).filter(models.Customer.customerNumber == customer_id).first()
    if not db_customer:
        logger.warning(f"Customer not found for deletion: ID {customer_id}")
        return False
    db.delete(db_customer)
    db.commit()
    logger.info(f"Customer deleted: ID {customer_id}")
    return True