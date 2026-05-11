from pydantic import BaseModel
from typing import Optional

class ProductLineBase(BaseModel):
    productLine: str
    textDescription: Optional[str] = None
    htmlDescription: Optional[str] = None

class ProductLineCreate(ProductLineBase):
    pass

class ProductLineUpdate(BaseModel):
    textDescription: Optional[str] = None
    htmlDescription: Optional[str] = None

class ProductLineOut(ProductLineBase):
    class Config:
        from_attributes = True
