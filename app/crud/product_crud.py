from sqlalchemy.orm import Session
from app import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_products(db: Session, skip: int = 0, limit: int = 100):
    products = db.query(models.Product).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(products)} products")
    return products


def get_product(db: Session, product_code: str):
    product = db.query(models.Product).filter(models.Product.productCode == product_code).first()
    if product:
        logger.info(f"Product found: {product_code}")
    else:
        logger.warning(f"Product not found: {product_code}")
    return product


def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    logger.info(f"Product created: {product.productCode}")
    return db_product


def update_product(db: Session, product_code: str, product_update: schemas.ProductUpdate):
    db_product = db.query(models.Product).filter(models.Product.productCode == product_code).first()
    if not db_product:
        logger.warning(f"Product not found for update: {product_code}")
        return None
    update_data = product_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_product, key, value)
    db.commit()
    db.refresh(db_product)
    logger.info(f"Product updated: {product_code}")
    return db_product


def delete_product(db: Session, product_code: str):
    db_product = db.query(models.Product).filter(models.Product.productCode == product_code).first()
    if not db_product:
        logger.warning(f"Product not found for deletion: {product_code}")
        return False
    db.delete(db_product)
    db.commit()
    logger.info(f"Product deleted: {product_code}")
    return True
