from fastapi import FastAPI
from . import models, database, logger
from .routers.customer_router import router as customer_router
from .routers.product_router import router as product_router
from .routers.productline_router import router as productline_router
from .routers.office_router import router as office_router
from .routers.employee_router import router as employee_router
from .routers.order_router import router as order_router
from .routers.orderdetail_router import router as orderdetail_router
from .routers.payment_router import router as payment_router

# Initialize logging
logger.init_logging()

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Customer API", description="API for managing customers with layered architecture")

app.include_router(customer_router, prefix="/api")
app.include_router(product_router, prefix="/api")
app.include_router(productline_router, prefix="/api")
app.include_router(office_router, prefix="/api")
app.include_router(employee_router, prefix="/api")
app.include_router(order_router, prefix="/api")
app.include_router(orderdetail_router, prefix="/api")
app.include_router(payment_router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Customer API"}