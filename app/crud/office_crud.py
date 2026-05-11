from sqlalchemy.orm import Session
from app import models, schemas
import logging

logger = logging.getLogger(__name__)

def get_offices(db: Session, skip: int = 0, limit: int = 100):
    offices = db.query(models.Office).offset(skip).limit(limit).all()
    logger.info(f"Retrieved {len(offices)} offices")
    return offices


def get_office(db: Session, office_code: str):
    office = db.query(models.Office).filter(models.Office.officeCode == office_code).first()
    if office:
        logger.info(f"Office found: {office_code}")
    else:
        logger.warning(f"Office not found: {office_code}")
    return office


def create_office(db: Session, office: schemas.OfficeCreate):
    db_office = models.Office(**office.model_dump())
    db.add(db_office)
    db.commit()
    db.refresh(db_office)
    logger.info(f"Office created: {office.officeCode}")
    return db_office


def update_office(db: Session, office_code: str, office_update: schemas.OfficeUpdate):
    db_office = db.query(models.Office).filter(models.Office.officeCode == office_code).first()
    if not db_office:
        logger.warning(f"Office not found for update: {office_code}")
        return None
    update_data = office_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_office, key, value)
    db.commit()
    db.refresh(db_office)
    logger.info(f"Office updated: {office_code}")
    return db_office


def delete_office(db: Session, office_code: str):
    db_office = db.query(models.Office).filter(models.Office.officeCode == office_code).first()
    if not db_office:
        logger.warning(f"Office not found for deletion: {office_code}")
        return False
    db.delete(db_office)
    db.commit()
    logger.info(f"Office deleted: {office_code}")
    return True
