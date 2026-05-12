from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import productline_crud
from schemas.productline_schemas import ProductLineCreate, ProductLineOut, ProductLineUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/", response_model=List[ProductLineOut])
def list_productlines(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /productlines - skip={skip}, limit={limit}")
    return productline_crud.get_productlines(db, skip=skip, limit=limit)

@router.get("/{productLine}", response_model=ProductLineOut)
def get_productline(productLine: str, db: Session = Depends(get_db)):
    logger.info(f"GET /productlines/{productLine}")
    return productline_crud.get_productline(db, productLine)

@router.get("/{productLine}/products")
def get_productline_with_products(productLine: str, db: Session = Depends(get_db)):
    logger.info(f"GET /productlines/{productLine}/products")
    pl = productline_crud.get_productline_with_products(db, productLine)
    return pl.products if pl.products else []

@router.post("/", response_model=ProductLineOut)
def create_productline(productline: ProductLineCreate, db: Session = Depends(get_db)):
    logger.info(f"POST /productlines - Creating: {productline.productLine}")
    return productline_crud.create_productline(db, productline)

@router.put("/{productLine}", response_model=ProductLineOut)
def update_productline(productLine: str, productline: ProductLineUpdate, db: Session = Depends(get_db)):
    logger.info(f"PUT /productlines/{productLine}")
    return productline_crud.update_productline(db, productLine, productline)

@router.delete("/{productLine}")
def delete_productline(productLine: str, db: Session = Depends(get_db)):
    logger.info(f"DELETE /productlines/{productLine}")
    return productline_crud.delete_productline(db, productLine)