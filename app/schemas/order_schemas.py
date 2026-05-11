from pydantic import BaseModel
from typing import Optional
from datetime import date

class OrderBase(BaseModel):
    orderDate: date
    requiredDate: date
    shippedDate: Optional[date] = None
    status: str
    comments: Optional[str] = None
    customerNumber: int

class OrderCreate(OrderBase):
    pass

class OrderUpdate(BaseModel):
    orderDate: Optional[date] = None
    requiredDate: Optional[date] = None
    shippedDate: Optional[date] = None
    status: Optional[str] = None
    comments: Optional[str] = None
    customerNumber: Optional[int] = None

class OrderOut(OrderBase):
    orderNumber: int

    class Config:
        from_attributes = True
