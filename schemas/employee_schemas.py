from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from logger import get_logger

logger = get_logger(__name__)

class EmployeeCreate(BaseModel):
    employeeNumber: int
    lastName: str
    firstName: str
    extension: str
    email: EmailStr
    officeCode: str
    reportsTo: Optional[int] = None
    jobTitle: str

    @validator('lastName', 'firstName')
    def max_50(cls, v, field):
        if len(v) > 50:
            logger.warning(f"Validation error: {field.name} exceeds 50 characters")
            raise ValueError(f'{field.name} must be max 50 characters')
        return v

class EmployeeOut(EmployeeCreate):
    class Config:
        orm_mode = True

class EmployeeUpdate(BaseModel):
    lastName: Optional[str] = None
    firstName: Optional[str] = None
    extension: Optional[str] = None
    email: Optional[EmailStr] = None
    officeCode: Optional[str] = None
    reportsTo: Optional[int] = None
    jobTitle: Optional[str] = None