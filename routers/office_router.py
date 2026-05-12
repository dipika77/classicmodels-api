from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import office_crud
from schemas.office_schemas import OfficeCreate, OfficeOut, OfficeUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/", response_model=List[OfficeOut])
def list_offices(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /offices - skip={skip}, limit={limit}")
    return office_crud.get_offices(db, skip=skip, limit=limit)

@router.get("/{officeCode}", response_model=OfficeOut)
def get_office(officeCode: str, db: Session = Depends(get_db)):
    logger.info(f"GET /offices/{officeCode}")
    return office_crud.get_office(db, officeCode)

@router.get("/{officeCode}/employees")
def get_office_with_employees(officeCode: str, db: Session = Depends(get_db)):
    logger.info(f"GET /offices/{officeCode}/employees")
    office = office_crud.get_office_with_employees(db, officeCode)
    return office.employees if office.employees else []

@router.post("/", response_model=OfficeOut)
def create_office(office: OfficeCreate, db: Session = Depends(get_db)):
    logger.info(f"POST /offices - Creating office: {office.officeCode}")
    return office_crud.create_office(db, office)

@router.put("/{officeCode}", response_model=OfficeOut)
def update_office(officeCode: str, office: OfficeUpdate, db: Session = Depends(get_db)):
    logger.info(f"PUT /offices/{officeCode}")
    return office_crud.update_office(db, officeCode, office)

@router.delete("/{officeCode}")
def delete_office(officeCode: str, db: Session = Depends(get_db)):
    logger.info(f"DELETE /offices/{officeCode}")
    return office_crud.delete_office(db, officeCode)