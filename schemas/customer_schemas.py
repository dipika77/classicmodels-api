from pydantic import BaseModel, validator
from typing import Optional, List
from decimal import Decimal
from datetime import date
from logger import get_logger

logger = get_logger(__name__)

class OrderOut(BaseModel):
    orderNumber: int
    orderDate: date
    requiredDate: date
    shippedDate: Optional[date] = None
    status: str
    comments: Optional[str] = None

    class Config:
        orm_mode = True

class PaymentOut(BaseModel):
    checkNumber: str
    paymentDate: date
    amount: Decimal

    class Config:
        orm_mode = True

class CustomerCreate(BaseModel):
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
    creditLimit: Optional[Decimal] = None

    @validator('customerName', 'contactLastName', 'contactFirstName')
    def max_50(cls, v, field):
        if len(v) > 50:
            logger.warning(f"Validation error: {field.name} exceeds 50 characters")
            raise ValueError(f'{field.name} must be max 50 characters')
        return v

    @validator('postalCode')
    def max_15(cls, v):
        if v and len(v) > 15:
            logger.warning("Validation error: postalCode exceeds 15 characters")
            raise ValueError('postalCode must be max 15 characters')
        return v

class CustomerOut(CustomerCreate):
    customerNumber: int
    orders: List[OrderOut] = []
    payments: List[PaymentOut] = []

    class Config:
        orm_mode = True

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
    creditLimit: Optional[Decimal] = None