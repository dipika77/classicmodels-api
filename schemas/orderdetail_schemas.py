from pydantic import BaseModel, validator
from typing import Optional
from decimal import Decimal
from logger import get_logger

logger = get_logger(__name__)

class OrderDetailCreate(BaseModel):
    orderNumber: int
    productCode: str
    quantityOrdered: int
    priceEach: Decimal
    orderLineNumber: int

    @validator('quantityOrdered')
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            logger.warning(f"Validation error: quantityOrdered must be > 0, got {v}")
            raise ValueError('quantityOrdered must be > 0')
        return v

    @validator('orderLineNumber')
    def line_number_range(cls, v):
        if v < 1 or v > 32767:
            logger.warning(f"Validation error: orderLineNumber must be 1-32767, got {v}")
            raise ValueError('orderLineNumber must be between 1 and 32767')
        return v

    @validator('priceEach')
    def price_must_be_positive(cls, v):
        if v <= 0:
            logger.warning(f"Validation error: priceEach must be > 0, got {v}")
            raise ValueError('priceEach must be > 0')
        return v

class OrderDetailOut(OrderDetailCreate):
    class Config:
        orm_mode = True

class OrderDetailUpdate(BaseModel):
    quantityOrdered: Optional[int] = None
    priceEach: Optional[Decimal] = None
    orderLineNumber: Optional[int] = None

    @validator('quantityOrdered')
    def quantity_must_be_positive(cls, v):
        if v is not None and v <= 0:
            logger.warning(f"Validation error: quantityOrdered must be > 0, got {v}")
            raise ValueError('quantityOrdered must be > 0')
        return v

    @validator('orderLineNumber')
    def line_number_range(cls, v):
        if v is not None and (v < 1 or v > 32767):
            logger.warning(f"Validation error: orderLineNumber must be 1-32767, got {v}")
            raise ValueError('orderLineNumber must be between 1 and 32767')
        return v