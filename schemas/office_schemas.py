from pydantic import BaseModel, validator
from typing import Optional
from logger import get_logger

logger = get_logger(__name__)

class OfficeCreate(BaseModel):
    officeCode: str
    city: str
    phone: str
    addressLine1: str
    addressLine2: Optional[str] = None
    state: Optional[str] = None
    country: str
    postalCode: str
    territory: str

    @validator('city', 'country')
    def max_50(cls, v, field):
        if len(v) > 50:
            logger.warning(f"Validation error: {field.name} exceeds 50 characters")
            raise ValueError(f'{field.name} must be max 50 characters')
        return v

    @validator('postalCode')
    def max_15(cls, v):
        if len(v) > 15:
            logger.warning("Validation error: postalCode exceeds 15 characters")
            raise ValueError('postalCode must be max 15 characters')
        return v

class OfficeOut(OfficeCreate):
    class Config:
        orm_mode = True

class OfficeUpdate(BaseModel):
    city: Optional[str] = None
    phone: Optional[str] = None
    addressLine1: Optional[str] = None
    addressLine2: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    postalCode: Optional[str] = None
    territory: Optional[str] = None