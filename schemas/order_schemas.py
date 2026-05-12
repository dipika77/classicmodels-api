from pydantic import BaseModel, validator
from typing import Optional, Literal
from datetime import date
from logger import get_logger

logger = get_logger(__name__)

ORDER_STATUSES = Literal[
    "Shipped", "Resolved", "Cancelled",
    "On Hold", "Disputed", "In Process"
]

class OrderCreate(BaseModel):
    orderNumber: int
    orderDate: date
    requiredDate: date
    shippedDate: Optional[date] = None
    status: ORDER_STATUSES
    comments: Optional[str] = None
    customerNumber: int

    @validator('requiredDate')
    def required_after_order(cls, v, values):
        if 'orderDate' in values and v < values['orderDate']:
            logger.warning("Validation error: requiredDate must be after orderDate")
            raise ValueError('requiredDate must be after orderDate')
        return v

class OrderOut(OrderCreate):
    class Config:
        orm_mode = True

class OrderUpdate(BaseModel):
    orderDate: Optional[date] = None
    requiredDate: Optional[date] = None
    shippedDate: Optional[date] = None
    status: Optional[ORDER_STATUSES] = None
    comments: Optional[str] = None
    customerNumber: Optional[int] = None