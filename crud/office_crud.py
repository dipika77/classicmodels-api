from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import Office
from schemas.office_schemas import OfficeCreate, OfficeUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_offices(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching offices - skip: {skip}, limit: {limit}")
    offices = db.query(Office).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(offices)} offices")
    return offices

def get_office(db: Session, officeCode: str):
    logger.info(f"Fetching office: {officeCode}")
    office = db.query(Office).filter(Office.officeCode == officeCode).first()
    if not office:
        logger.warning(f"Office not found: {officeCode}")
        raise HTTPException(status_code=404, detail=f"Office '{officeCode}' not found")
    return office

def create_office(db: Session, data: OfficeCreate):
    logger.info(f"Creating office: {data.officeCode}")
    try:
        office = Office(**data.dict())
        db.add(office)
        db.commit()
        db.refresh(office)
        logger.info(f"Office created: {office.officeCode}")
        return office
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating office: {e}")
        raise HTTPException(
            status_code=422,
            detail=f"Office '{data.officeCode}' already exists"
        )

def update_office(db: Session, officeCode: str, data: OfficeUpdate):
    logger.info(f"Updating office: {officeCode}")
    office = db.query(Office).filter(Office.officeCode == officeCode).first()
    if not office:
        logger.warning(f"Update failed - Office not found: {officeCode}")
        raise HTTPException(status_code=404, detail=f"Office '{officeCode}' not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(office, key, value)
    db.commit()
    db.refresh(office)
    logger.info(f"Office updated: {officeCode}")
    return office

def delete_office(db: Session, officeCode: str):
    logger.info(f"Deleting office: {officeCode}")
    office = db.query(Office).filter(Office.officeCode == officeCode).first()
    if not office:
        logger.warning(f"Delete failed - Office not found: {officeCode}")
        raise HTTPException(status_code=404, detail=f"Office '{officeCode}' not found")
    try:
        db.delete(office)
        db.commit()
        logger.info(f"Office deleted: {officeCode}")
        return {"message": f"Office '{officeCode}' deleted successfully"}
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Delete failed - employees still reference this office: {e}")
        raise HTTPException(
            status_code=409,
            detail=f"Cannot delete office '{officeCode}' — employees still reference it"
        )

def get_office_with_employees(db: Session, officeCode: str):
    logger.info(f"Fetching office with employees: {officeCode}")
    office = db.query(Office).filter(Office.officeCode == officeCode).first()
    if not office:
        logger.warning(f"Office not found: {officeCode}")
        raise HTTPException(status_code=404, detail=f"Office '{officeCode}' not found")
    return office