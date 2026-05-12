from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import Product
from schemas.product_schemas import ProductCreate, ProductUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_products(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching products - skip: {skip}, limit: {limit}")
    products = db.query(Product).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(products)} products")
    return products

def get_product(db: Session, product_code: str):
    logger.info(f"Fetching product: {product_code}")
    product = db.query(Product).filter(Product.productCode == product_code).first()
    if not product:
        logger.warning(f"Product not found: {product_code}")
        raise HTTPException(status_code=404, detail=f"Product '{product_code}' not found")
    return product

def create_product(db: Session, data: ProductCreate):
    logger.info(f"Creating product: {data.productCode}")
    try:
        product = Product(**data.dict())
        db.add(product)
        db.commit()
        db.refresh(product)
        logger.info(f"Product created: {product.productCode}")
        return product
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating product: {e}")
        raise HTTPException(
            status_code=422,
            detail=f"Invalid productLine '{data.productLine}' — does not exist in productlines table"
        )

def update_product(db: Session, product_code: str, data: ProductUpdate):
    logger.info(f"Updating product: {product_code}")
    product = db.query(Product).filter(Product.productCode == product_code).first()
    if not product:
        logger.warning(f"Update failed - Product not found: {product_code}")
        raise HTTPException(status_code=404, detail=f"Product '{product_code}' not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(product, key, value)
    try:
        db.commit()
        db.refresh(product)
        logger.info(f"Product updated: {product_code}")
        return product
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError updating product: {e}")
        raise HTTPException(status_code=422, detail="Invalid foreign key value")

def delete_product(db: Session, product_code: str):
    logger.info(f"Deleting product: {product_code}")
    product = db.query(Product).filter(Product.productCode == product_code).first()
    if not product:
        logger.warning(f"Delete failed - Product not found: {product_code}")
        raise HTTPException(status_code=404, detail=f"Product '{product_code}' not found")
    db.delete(product)
    db.commit()
    logger.info(f"Product deleted: {product_code}")
    return {"message": f"Product '{product_code}' deleted successfully"}

def get_product_with_orderdetails(db: Session, product_code: str):
    logger.info(f"Fetching product with orderdetails: {product_code}")
    product = db.query(Product).filter(Product.productCode == product_code).first()
    if not product:
        logger.warning(f"Product not found: {product_code}")
        raise HTTPException(status_code=404, detail=f"Product '{product_code}' not found")
    return product