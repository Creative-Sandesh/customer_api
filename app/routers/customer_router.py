from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, models, schemas, database
import logging
import asyncio
import time

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/customers/", response_model=List[schemas.CustomerOut])
def read_customers(skip: int = 0, limit: int = 10, db: Session = Depends(database.get_db)):
    logger.info(f"GET /customers/ with skip={skip}, limit={limit}")
    customers = crud.get_customers(db, skip=skip, limit=limit)
    logger.info(f"GET /customers/ returned {len(customers)} records")
    return customers

@router.get("/customers/{customer_id}", response_model=schemas.CustomerOut)
def read_customer(customer_id: int, db: Session = Depends(database.get_db)):
    logger.info(f"GET /customers/{customer_id}")
    db_customer = crud.get_customer(db, customer_id=customer_id)
    if db_customer is None:
        logger.error(f"Customer not found: ID {customer_id}")
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

@router.post("/customers/", response_model=schemas.CustomerOut)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(database.get_db)):
    logger.info("POST /customers/")
    return crud.create_customer(db=db, customer=customer)

@router.put("/customers/{customer_id}", response_model=schemas.CustomerOut)
def update_customer(customer_id: int, customer: schemas.CustomerUpdate, db: Session = Depends(database.get_db)):
    logger.info(f"PUT /customers/{customer_id}")
    db_customer = crud.update_customer(db, customer_id=customer_id, customer_update=customer)
    if db_customer is None:
        logger.error(f"Customer not found for update: ID {customer_id}")
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

@router.delete("/customers/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(database.get_db)):
    logger.info(f"DELETE /customers/{customer_id}")
    success = crud.delete_customer(db, customer_id=customer_id)
    if not success:
        logger.error(f"Customer not found for deletion: ID {customer_id}")
        raise HTTPException(status_code=404, detail="Customer not found")
    logger.info(f"DELETE /customers/{customer_id} succeeded")
    return {"message": "Customer deleted successfully"}


@router.get("/customers/count")
def count_customers(db: Session = Depends(database.get_db)):
    logger.info("GET /customers/count")
    count = crud.count_customers(db)
    logger.info(f"GET /customers/count returned {count}")
    return {"count": count}


@router.get("/orders/count")
def count_orders(db: Session = Depends(database.get_db)):
    logger.info("GET /orders/count")
    count = crud.count_orders(db)
    logger.info(f"GET /orders/count returned {count}")
    return {"count": count}


@router.get("/products/count")
def count_products(db: Session = Depends(database.get_db)):
    logger.info("GET /products/count")
    count = crud.count_products(db)
    logger.info(f"GET /products/count returned {count}")
    return {"count": count}


@router.get("/employees/count")
def count_employees(db: Session = Depends(database.get_db)):
    logger.info("GET /employees/count")
    count = crud.count_employees(db)
    logger.info(f"GET /employees/count returned {count}")
    return {"count": count}


@router.get("/offices/count")
def count_offices(db: Session = Depends(database.get_db)):
    logger.info("GET /offices/count")
    count = crud.count_offices(db)
    logger.info(f"GET /offices/count returned {count}")
    return {"count": count}


@router.get("/payments/count")
def count_payments(db: Session = Depends(database.get_db)):
    logger.info("GET /payments/count")
    count = crud.count_payments(db)
    logger.info(f"GET /payments/count returned {count}")
    return {"count": count}


@router.get("/orderdetails/count")
def count_orderdetails(db: Session = Depends(database.get_db)):
    logger.info("GET /orderdetails/count")
    count = crud.count_orderdetails(db)
    logger.info(f"GET /orderdetails/count returned {count}")
    return {"count": count}


@router.get("/productlines/count")
def count_productlines(db: Session = Depends(database.get_db)):
    logger.info("GET /productlines/count")
    count = crud.count_productlines(db)
    logger.info(f"GET /productlines/count returned {count}")
    return {"count": count}


def _run_count_in_executor(count_func):
    db = database.SessionLocal()
    try:
        return count_func(db)
    finally:
        db.close()


@router.get("/overall_counts")
async def overall_counts():
    logger.info("GET /overall_counts called")
    start_time = time.perf_counter()

    count_functions = {
        "customers": crud.count_customers,
        "orders": crud.count_orders,
        "products": crud.count_products,
        "employees": crud.count_employees,
        "offices": crud.count_offices,
        "payments": crud.count_payments,
        "orderdetails": crud.count_orderdetails,
        "productlines": crud.count_productlines,
    }

    logger.info("Starting all count tasks concurrently")
    loop = asyncio.get_running_loop()
    tasks = [
        loop.run_in_executor(None, _run_count_in_executor, func)
        for func in count_functions.values()
    ]

    results = await asyncio.gather(*tasks)
    logger.info("asyncio.gather completed all tasks")

    response = dict(zip(count_functions.keys(), results))
    elapsed = time.perf_counter() - start_time
    logger.info(f"/overall_counts responded in {elapsed:.4f}s")
    return response