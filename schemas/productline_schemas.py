from pydantic import BaseModel, validator
from typing import Optional
from logger import get_logger

logger = get_logger(__name__)

class ProductLineCreate(BaseModel):
    productLine: str
    textDescription: Optional[str] = None
    htmlDescription: Optional[str] = None

    @validator('productLine')
    def productline_max_length(cls, v):
        if len(v) > 50:
            logger.warning(f"Validation error: productLine exceeds 50 characters")
            raise ValueError('productLine must be max 50 characters')
        return v

    @validator('textDescription')
    def textdesc_max_length(cls, v):
        if v and len(v) > 4000:
            logger.warning(f"Validation error: textDescription exceeds 4000 characters")
            raise ValueError('textDescription must be max 4000 characters')
        return v

class ProductLineOut(BaseModel):
    productLine: str
    textDescription: Optional[str] = None
    htmlDescription: Optional[str] = None
    # image excluded from response — binary data not JSON serializable

    class Config:
        orm_mode = True

class ProductLineUpdate(BaseModel):
    textDescription: Optional[str] = None
    htmlDescription: Optional[str] = None