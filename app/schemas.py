from pydantic import BaseModel
from typing import Optional, List
from datetime import date
import logging

logger = logging.getLogger(__name__)

class CustomerBase(BaseModel):
    customerName: str
    contactLastName: str
    contactFirstName: str
    phone: str
    addressLine1: str
    addressLine2: Optional[str] = None
    city: str
    state: Optional[str] = None
    postalCode: Optional[str] = None
    country: str
    salesRepEmployeeNumber: Optional[int] = None
    creditLimit: Optional[float] = None

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    customerName: Optional[str] = None
    contactLastName: Optional[str] = None
    contactFirstName: Optional[str] = None
    phone: Optional[str] = None
    addressLine1: Optional[str] = None
    addressLine2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postalCode: Optional[str] = None
    country: Optional[str] = None
    salesRepEmployeeNumber: Optional[int] = None
    creditLimit: Optional[float] = None

class OrderBase(BaseModel):
    orderDate: date
    requiredDate: date
    shippedDate: Optional[date] = None
    status: str
    comments: Optional[str] = None

class OrderDetailBase(BaseModel):
    productCode: str
    quantityOrdered: int
    priceEach: float
    orderLineNumber: int

class OrderDetailOut(OrderDetailBase):
    orderNumber: int

class OrderOut(OrderBase):
    orderNumber: int
    customerNumber: int
    orderdetails: List[OrderDetailOut] = []

class PaymentBase(BaseModel):
    checkNumber: str
    paymentDate: date
    amount: float

class PaymentOut(PaymentBase):
    customerNumber: int

class CustomerOut(CustomerBase):
    customerNumber: int
    orders: List[OrderOut] = []
    payments: List[PaymentOut] = []

    class Config:
        from_attributes = True