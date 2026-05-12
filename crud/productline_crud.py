from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import ProductLine
from schemas.productline_schemas import ProductLineCreate, ProductLineUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_productlines(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching productlines - skip: {skip}, limit: {limit}")
    productlines = db.query(ProductLine).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(productlines)} productlines")
    return productlines

def get_productline(db: Session, productLine: str):
    logger.info(f"Fetching productline: {productLine}")
    pl = db.query(ProductLine).filter(ProductLine.productLine == productLine).first()
    if not pl:
        logger.warning(f"ProductLine not found: {productLine}")
        raise HTTPException(status_code=404, detail=f"ProductLine '{productLine}' not found")
    return pl

def create_productline(db: Session, data: ProductLineCreate):
    logger.info(f"Creating productline: {data.productLine}")
    try:
        pl = ProductLine(**data.dict())
        db.add(pl)
        db.commit()
        db.refresh(pl)
        logger.info(f"ProductLine created: {pl.productLine}")
        return pl
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating productline: {e}")
        raise HTTPException(
            status_code=422,
            detail=f"ProductLine '{data.productLine}' already exists"
        )

def update_productline(db: Session, productLine: str, data: ProductLineUpdate):
    logger.info(f"Updating productline: {productLine}")
    pl = db.query(ProductLine).filter(ProductLine.productLine == productLine).first()
    if not pl:
        logger.warning(f"Update failed - ProductLine not found: {productLine}")
        raise HTTPException(status_code=404, detail=f"ProductLine '{productLine}' not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(pl, key, value)
    db.commit()
    db.refresh(pl)
    logger.info(f"ProductLine updated: {productLine}")
    return pl

def delete_productline(db: Session, productLine: str):
    logger.info(f"Deleting productline: {productLine}")
    pl = db.query(ProductLine).filter(ProductLine.productLine == productLine).first()
    if not pl:
        logger.warning(f"Delete failed - ProductLine not found: {productLine}")
        raise HTTPException(status_code=404, detail=f"ProductLine '{productLine}' not found")
    try:
        db.delete(pl)
        db.commit()
        logger.info(f"ProductLine deleted: {productLine}")
        return {"message": f"ProductLine '{productLine}' deleted successfully"}
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Delete failed - products still reference this productline: {e}")
        raise HTTPException(
            status_code=409,
            detail=f"Cannot delete '{productLine}' — products still reference it"
        )

def get_productline_with_products(db: Session, productLine: str):
    logger.info(f"Fetching productline with products: {productLine}")
    pl = db.query(ProductLine).filter(ProductLine.productLine == productLine).first()
    if not pl:
        logger.warning(f"ProductLine not found: {productLine}")
        raise HTTPException(status_code=404, detail=f"ProductLine '{productLine}' not found")
    return pl