from sqlalchemy.orm import Session
from app import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_productlines(db: Session, skip: int = 0, limit: int = 100):
    productlines = db.query(models.ProductLine).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(productlines)} product lines")
    return productlines


def get_productline(db: Session, product_line: str):
    productline = db.query(models.ProductLine).filter(models.ProductLine.productLine == product_line).first()
    if productline:
        logger.info(f"Product line found: {product_line}")
    else:
        logger.warning(f"Product line not found: {product_line}")
    return productline


def create_productline(db: Session, productline: schemas.ProductLineCreate):
    db_productline = models.ProductLine(**productline.model_dump())
    db.add(db_productline)
    db.commit()
    db.refresh(db_productline)
    logger.info(f"Product line created: {productline.productLine}")
    return db_productline


def update_productline(db: Session, product_line: str, productline_update: schemas.ProductLineUpdate):
    db_productline = db.query(models.ProductLine).filter(models.ProductLine.productLine == product_line).first()
    if not db_productline:
        logger.warning(f"Product line not found for update: {product_line}")
        return None
    update_data = productline_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_productline, key, value)
    db.commit()
    db.refresh(db_productline)
    logger.info(f"Product line updated: {product_line}")
    return db_productline


def delete_productline(db: Session, product_line: str):
    db_productline = db.query(models.ProductLine).filter(models.ProductLine.productLine == product_line).first()
    if not db_productline:
        logger.warning(f"Product line not found for deletion: {product_line}")
        return False
    db.delete(db_productline)
    db.commit()
    logger.info(f"Product line deleted: {product_line}")
    return True
