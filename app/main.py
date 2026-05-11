from fastapi import FastAPI
from . import models, database, logger
from .routers.customer_router import router

# Initialize logging
logger.init_logging()

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Customer API", description="API for managing customers with layered architecture")

app.include_router(router, prefix="/api", tags=["customers"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Customer API"}