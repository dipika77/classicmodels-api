from pydantic import BaseModel, validator
from typing import Optional
from decimal import Decimal
from datetime import date
from logger import get_logger

logger = get_logger(__name__)

class PaymentCreate(BaseModel):
    customerNumber: int
    checkNumber: str
    paymentDate: date
    amount: Decimal

    @validator('checkNumber')
    def check_number_max_length(cls, v):
        if len(v) > 50:
            logger.warning(f"Validation error: checkNumber exceeds 50 characters")
            raise ValueError('checkNumber must be max 50 characters')
        return v

    @validator('amount')
    def amount_must_be_positive(cls, v):
        if v <= 0:
            logger.warning(f"Validation error: amount must be > 0, got {v}")
            raise ValueError('amount must be > 0')
        return v

    @validator('paymentDate')
    def date_not_in_future(cls, v):
        if v > date.today():
            logger.warning(f"Validation error: paymentDate cannot be in the future")
            raise ValueError('paymentDate cannot be in the future')
        return v

class PaymentOut(PaymentCreate):
    class Config:
        orm_mode = True

class PaymentUpdate(BaseModel):
    paymentDate: Optional[date] = None
    amount: Optional[Decimal] = None

    @validator('amount')
    def amount_must_be_positive(cls, v):
        if v is not None and v <= 0:
            logger.warning(f"Validation error: amount must be > 0, got {v}")
            raise ValueError('amount must be > 0')
        return v

    @validator('paymentDate')
    def date_not_in_future(cls, v):
        if v is not None and v > date.today():
            logger.warning(f"Validation error: paymentDate cannot be in the future")
            raise ValueError('paymentDate cannot be in the future')
        return v