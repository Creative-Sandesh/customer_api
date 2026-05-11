from pydantic import BaseModel

class OrderDetailBase(BaseModel):
    orderNumber: int
    productCode: str
    quantityOrdered: int
    priceEach: float
    orderLineNumber: int

class OrderDetailCreate(OrderDetailBase):
    pass

class OrderDetailUpdate(BaseModel):
    quantityOrdered: int | None = None
    priceEach: float | None = None
    orderLineNumber: int | None = None

class OrderDetailOut(OrderDetailBase):
    class Config:
        from_attributes = True
