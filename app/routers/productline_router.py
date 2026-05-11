from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas, database
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/productlines/", response_model=List[schemas.ProductLineOut], tags=["productlines"])
def read_productlines(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    logger.info(f"GET /productlines/ with skip={skip}, limit={limit}")
    items = crud.get_productlines(db, skip=skip, limit=limit)
    logger.info(f"GET /productlines/ returned {len(items)} items")
    return items

@router.get("/productlines/{product_line}", response_model=schemas.ProductLineOut, tags=["productlines"])
def read_productline(product_line: str, db: Session = Depends(database.get_db)):
    logger.info(f"GET /productlines/{product_line}")
    item = crud.get_productline(db, product_line=product_line)
    if item is None:
        logger.error(f"Product line not found: {product_line}")
        raise HTTPException(status_code=404, detail="Product line not found")
    return item

@router.post("/productlines/", response_model=schemas.ProductLineOut, tags=["productlines"])
def create_productline(product_line: schemas.ProductLineCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /productlines/")
    return crud.create_productline(db=db, productline=product_line)

@router.put("/productlines/{product_line}", response_model=schemas.ProductLineOut, tags=["productlines"])
def update_productline(product_line: str, product_line_update: schemas.ProductLineUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /productlines/{product_line}")
    updated = crud.update_productline(db, product_line=product_line, productline_update=product_line_update)
    if updated is None:
        logger.error(f"Product line not found for update: {product_line}")
        raise HTTPException(status_code=404, detail="Product line not found")
    return updated

@router.delete("/productlines/{product_line}", tags=["productlines"])
def delete_productline(product_line: str, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /productlines/{product_line}")
    success = crud.delete_productline(db, product_line=product_line)
    if not success:
        logger.error(f"Product line not found for deletion: {product_line}")
        raise HTTPException(status_code=404, detail="Product line not found")
    logger.info(f"DELETE /productlines/{product_line} succeeded")
    return {"message": "Product line deleted successfully"}
