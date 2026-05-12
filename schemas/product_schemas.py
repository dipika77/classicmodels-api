from pydantic import BaseModel, validator
from typing import Optional
from decimal import Decimal
from logger import get_logger

logger = get_logger(__name__)

class ProductCreate(BaseModel):
    productCode: str
    productName: str
    productLine: str
    productScale: str
    productVendor: str
    productDescription: str
    quantityInStock: int
    buyPrice: Decimal
    MSRP: Decimal

    @validator('quantityInStock')
    def quantity_must_be_positive(cls, v):
        if v < 0:
            logger.warning(f"Validation error: quantityInStock must be >= 0, got {v}")
            raise ValueError('quantityInStock must be >= 0')
        return v

    @validator('MSRP')
    def msrp_must_be_gte_buyprice(cls, v, values):
        if 'buyPrice' in values and v < values['buyPrice']:
            logger.warning(f"Validation error: MSRP must be >= buyPrice")
            raise ValueError('MSRP must be >= buyPrice')
        return v

class ProductOut(ProductCreate):
    class Config:
        orm_mode = True

class ProductUpdate(BaseModel):
    productName: Optional[str] = None
    productLine: Optional[str] = None
    productScale: Optional[str] = None
    productVendor: Optional[str] = None
    productDescription: Optional[str] = None
    quantityInStock: Optional[int] = None
    buyPrice: Optional[Decimal] = None
    MSRP: Optional[Decimal] = None