from pydantic import BaseModel
from datetime import date

class PaymentBase(BaseModel):
    customerNumber: int
    checkNumber: str
    paymentDate: date
    amount: float

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    paymentDate: date | None = None
    amount: float | None = None

class PaymentOut(PaymentBase):
    class Config:
        from_attributes = True
