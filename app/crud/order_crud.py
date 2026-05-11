from sqlalchemy.orm import Session
from app import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_orders(db: Session, skip: int = 0, limit: int = 100):
    orders = db.query(models.Order).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(orders)} orders")
    return orders


def get_order(db: Session, order_number: int):
    order = db.query(models.Order).filter(models.Order.orderNumber == order_number).first()
    if order:
        logger.info(f"Order found: {order_number}")
    else:
        logger.warning(f"Order not found: {order_number}")
    return order


def create_order(db: Session, order: schemas.OrderCreate):
    db_order = models.Order(**order.model_dump())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    logger.info(f"Order created: {db_order.orderNumber}")
    return db_order


def update_order(db: Session, order_number: int, order_update: schemas.OrderUpdate):
    db_order = db.query(models.Order).filter(models.Order.orderNumber == order_number).first()
    if not db_order:
        logger.warning(f"Order not found for update: {order_number}")
        return None
    update_data = order_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_order, key, value)
    db.commit()
    db.refresh(db_order)
    logger.info(f"Order updated: {order_number}")
    return db_order


def delete_order(db: Session, order_number: int):
    db_order = db.query(models.Order).filter(models.Order.orderNumber == order_number).first()
    if not db_order:
        logger.warning(f"Order not found for deletion: {order_number}")
        return False
    db.delete(db_order)
    db.commit()
    logger.info(f"Order deleted: {order_number}")
    return True
