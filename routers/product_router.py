from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import product_crud
from schemas.product_schemas import ProductCreate, ProductOut, ProductUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/", response_model=List[ProductOut])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /products - skip={skip}, limit={limit}")
    return product_crud.get_products(db, skip=skip, limit=limit)

@router.get("/{productCode}", response_model=ProductOut)
def get_product(productCode: str, db: Session = Depends(get_db)):
    logger.info(f"GET /products/{productCode}")
    return product_crud.get_product(db, productCode)

@router.get("/{productCode}/orderdetails")
def get_product_orderdetails(productCode: str, db: Session = Depends(get_db)):
    logger.info(f"GET /products/{productCode}/orderdetails")
    product = product_crud.get_product_with_orderdetails(db, productCode)
    return product.orderdetails if product.orderdetails else []

@router.post("/", response_model=ProductOut)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    logger.info(f"POST /products - Creating product: {product.productCode}")
    return product_crud.create_product(db, product)

@router.put("/{productCode}", response_model=ProductOut)
def update_product(productCode: str, product: ProductUpdate, db: Session = Depends(get_db)):
    logger.info(f"PUT /products/{productCode}")
    return product_crud.update_product(db, productCode, product)

@router.delete("/{productCode}")
def delete_product(productCode: str, db: Session = Depends(get_db)):
    logger.info(f"DELETE /products/{productCode}")
    return product_crud.delete_product(db, productCode)