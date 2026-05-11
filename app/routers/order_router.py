from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas, database
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/orders/", response_model=List[schemas.OrderOut], tags=["orders"])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    logger.info(f"GET /orders/ with skip={skip}, limit={limit}")
    orders = crud.get_orders(db, skip=skip, limit=limit)
    logger.info(f"GET /orders/ returned {len(orders)} orders")
    return orders

@router.get("/orders/{order_number}", response_model=schemas.OrderOut, tags=["orders"])
def read_order(order_number: int, db: Session = Depends(database.get_db)):
    logger.info(f"GET /orders/{order_number}")
    order = crud.get_order(db, order_number=order_number)
    if order is None:
        logger.error(f"Order not found: {order_number}")
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.post("/orders/", response_model=schemas.OrderOut, tags=["orders"])
def create_order(order: schemas.OrderCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /orders/")
    return crud.create_order(db=db, order=order)

@router.put("/orders/{order_number}", response_model=schemas.OrderOut, tags=["orders"])
def update_order(order_number: int, order: schemas.OrderUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /orders/{order_number}")
    updated = crud.update_order(db, order_number=order_number, order_update=order)
    if updated is None:
        logger.error(f"Order not found for update: {order_number}")
        raise HTTPException(status_code=404, detail="Order not found")
    return updated

@router.delete("/orders/{order_number}", tags=["orders"])
def delete_order(order_number: int, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /orders/{order_number}")
    success = crud.delete_order(db, order_number=order_number)
    if not success:
        logger.error(f"Order not found for deletion: {order_number}")
        raise HTTPException(status_code=404, detail="Order not found")
    logger.info(f"DELETE /orders/{order_number} succeeded")
    return {"message": "Order deleted successfully"}
