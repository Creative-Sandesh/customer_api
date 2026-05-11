from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas, database
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/products/", response_model=List[schemas.ProductOut], tags=["products"])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    logger.info(f"GET /products/ with skip={skip}, limit={limit}")
    products = crud.get_products(db, skip=skip, limit=limit)
    logger.info(f"GET /products/ returned {len(products)} products")
    return products

@router.get("/products/{product_code}", response_model=schemas.ProductOut, tags=["products"])
def read_product(product_code: str, db: Session = Depends(database.get_db)):
    logger.info(f"GET /products/{product_code}")
    product = crud.get_product(db, product_code=product_code)
    if product is None:
        logger.error(f"Product not found: {product_code}")
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/products/", response_model=schemas.ProductOut, tags=["products"])
def create_product(product: schemas.ProductCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /products/")
    return crud.create_product(db=db, product=product)

@router.put("/products/{product_code}", response_model=schemas.ProductOut, tags=["products"])
def update_product(product_code: str, product: schemas.ProductUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /products/{product_code}")
    updated = crud.update_product(db, product_code=product_code, product_update=product)
    if updated is None:
        logger.error(f"Product not found for update: {product_code}")
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

@router.delete("/products/{product_code}", tags=["products"])
def delete_product(product_code: str, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /products/{product_code}")
    success = crud.delete_product(db, product_code=product_code)
    if not success:
        logger.error(f"Product not found for deletion: {product_code}")
        raise HTTPException(status_code=404, detail="Product not found")
    logger.info(f"DELETE /products/{product_code} succeeded")
    return {"message": "Product deleted successfully"}
