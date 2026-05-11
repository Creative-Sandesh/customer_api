from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas, database
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/offices/", response_model=List[schemas.OfficeOut], tags=["offices"])
def read_offices(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    logger.info(f"GET /offices/ with skip={skip}, limit={limit}")
    offices = crud.get_offices(db, skip=skip, limit=limit)
    logger.info(f"GET /offices/ returned {len(offices)} offices")
    return offices

@router.get("/offices/{office_code}", response_model=schemas.OfficeOut, tags=["offices"])
def read_office(office_code: str, db: Session = Depends(database.get_db)):
    logger.info(f"GET /offices/{office_code}")
    office = crud.get_office(db, office_code=office_code)
    if office is None:
        logger.error(f"Office not found: {office_code}")
        raise HTTPException(status_code=404, detail="Office not found")
    return office

@router.post("/offices/", response_model=schemas.OfficeOut, tags=["offices"])
def create_office(office: schemas.OfficeCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /offices/")
    return crud.create_office(db=db, office=office)

@router.put("/offices/{office_code}", response_model=schemas.OfficeOut, tags=["offices"])
def update_office(office_code: str, office: schemas.OfficeUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /offices/{office_code}")
    updated = crud.update_office(db, office_code=office_code, office_update=office)
    if updated is None:
        logger.error(f"Office not found for update: {office_code}")
        raise HTTPException(status_code=404, detail="Office not found")
    return updated

@router.delete("/offices/{office_code}", tags=["offices"])
def delete_office(office_code: str, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /offices/{office_code}")
    success = crud.delete_office(db, office_code=office_code)
    if not success:
        logger.error(f"Office not found for deletion: {office_code}")
        raise HTTPException(status_code=404, detail="Office not found")
    logger.info(f"DELETE /offices/{office_code} succeeded")
    return {"message": "Office deleted successfully"}
