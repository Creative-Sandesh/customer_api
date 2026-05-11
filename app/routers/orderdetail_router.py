from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas, database
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/orderdetails/", response_model=List[schemas.OrderDetailOut], tags=["orderdetails"])
def read_orderdetails(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    logger.info(f"GET /orderdetails/ with skip={skip}, limit={limit}")
    details = crud.get_orderdetails(db, skip=skip, limit=limit)
    logger.info(f"GET /orderdetails/ returned {len(details)} records")
    return details

@router.get("/orderdetails/{order_number}/{product_code}", response_model=schemas.OrderDetailOut, tags=["orderdetails"])
def read_orderdetail(order_number: int, product_code: str, db: Session = Depends(database.get_db)):
    logger.info(f"GET /orderdetails/{order_number}/{product_code}")
    detail = crud.get_orderdetail(db, order_number=order_number, product_code=product_code)
    if detail is None:
        logger.error(f"Order detail not found: {order_number} / {product_code}")
        raise HTTPException(status_code=404, detail="Order detail not found")
    return detail

@router.post("/orderdetails/", response_model=schemas.OrderDetailOut, tags=["orderdetails"])
def create_orderdetail(orderdetail: schemas.OrderDetailCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /orderdetails/")
    return crud.create_orderdetail(db=db, orderdetail=orderdetail)

@router.put("/orderdetails/{order_number}/{product_code}", response_model=schemas.OrderDetailOut, tags=["orderdetails"])
def update_orderdetail(order_number: int, product_code: str, orderdetail: schemas.OrderDetailUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /orderdetails/{order_number}/{product_code}")
    updated = crud.update_orderdetail(db, order_number=order_number, product_code=product_code, orderdetail_update=orderdetail)
    if updated is None:
        logger.error(f"Order detail not found for update: {order_number} / {product_code}")
        raise HTTPException(status_code=404, detail="Order detail not found")
    return updated

@router.delete("/orderdetails/{order_number}/{product_code}", tags=["orderdetails"])
def delete_orderdetail(order_number: int, product_code: str, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /orderdetails/{order_number}/{product_code}")
    success = crud.delete_orderdetail(db, order_number=order_number, product_code=product_code)
    if not success:
        logger.error(f"Order detail not found for deletion: {order_number} / {product_code}")
        raise HTTPException(status_code=404, detail="Order detail not found")
    logger.info(f"DELETE /orderdetails/{order_number}/{product_code} succeeded")
    return {"message": "Order detail deleted successfully"}
