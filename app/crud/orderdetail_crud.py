from sqlalchemy.orm import Session
from app import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_orderdetails(db: Session, skip: int = 0, limit: int = 100):
    orderdetails = db.query(models.OrderDetail).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(orderdetails)} order details")
    return orderdetails


def get_orderdetail(db: Session, order_number: int, product_code: str):
    orderdetail = db.query(models.OrderDetail).filter(
        models.OrderDetail.orderNumber == order_number,
        models.OrderDetail.productCode == product_code
    ).first()
    if orderdetail:
        logger.info(f"Order detail found: {order_number} / {product_code}")
    else:
        logger.warning(f"Order detail not found: {order_number} / {product_code}")
    return orderdetail


def create_orderdetail(db: Session, orderdetail: schemas.OrderDetailCreate):
    db_orderdetail = models.OrderDetail(**orderdetail.model_dump())
    db.add(db_orderdetail)
    db.commit()
    db.refresh(db_orderdetail)
    logger.info(f"Order detail created: {db_orderdetail.orderNumber} / {db_orderdetail.productCode}")
    return db_orderdetail


def update_orderdetail(db: Session, order_number: int, product_code: str, orderdetail_update: schemas.OrderDetailUpdate):
    db_orderdetail = db.query(models.OrderDetail).filter(
        models.OrderDetail.orderNumber == order_number,
        models.OrderDetail.productCode == product_code
    ).first()
    if not db_orderdetail:
        logger.warning(f"Order detail not found for update: {order_number} / {product_code}")
        return None
    update_data = orderdetail_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_orderdetail, key, value)
    db.commit()
    db.refresh(db_orderdetail)
    logger.info(f"Order detail updated: {order_number} / {product_code}")
    return db_orderdetail


def delete_orderdetail(db: Session, order_number: int, product_code: str):
    db_orderdetail = db.query(models.OrderDetail).filter(
        models.OrderDetail.orderNumber == order_number,
        models.OrderDetail.productCode == product_code
    ).first()
    if not db_orderdetail:
        logger.warning(f"Order detail not found for deletion: {order_number} / {product_code}")
        return False
    db.delete(db_orderdetail)
    db.commit()
    logger.info(f"Order detail deleted: {order_number} / {product_code}")
    return True
