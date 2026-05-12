from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import OrderDetail
from schemas.orderdetail_schemas import OrderDetailCreate, OrderDetailUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_orderdetails(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching orderdetails - skip: {skip}, limit: {limit}")
    orderdetails = db.query(OrderDetail).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(orderdetails)} orderdetails")
    return orderdetails

def get_orderdetail(db: Session, orderNumber: int, productCode: str):
    logger.info(f"Fetching orderdetail: order={orderNumber}, product={productCode}")
    od = db.query(OrderDetail).filter(
        OrderDetail.orderNumber == orderNumber,
        OrderDetail.productCode == productCode
    ).first()
    if not od:
        logger.warning(f"OrderDetail not found: order={orderNumber}, product={productCode}")
        raise HTTPException(
            status_code=404,
            detail=f"OrderDetail for order '{orderNumber}' and product '{productCode}' not found"
        )
    return od

def create_orderdetail(db: Session, data: OrderDetailCreate):
    logger.info(f"Creating orderdetail: order={data.orderNumber}, product={data.productCode}")
    try:
        od = OrderDetail(**data.dict())
        db.add(od)
        db.commit()
        db.refresh(od)
        logger.info(f"OrderDetail created: order={od.orderNumber}, product={od.productCode}")
        return od
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating orderdetail: {e}")
        raise HTTPException(
            status_code=422,
            detail=f"Invalid orderNumber '{data.orderNumber}' or productCode '{data.productCode}' — referenced record does not exist"
        )

def update_orderdetail(db: Session, orderNumber: int, productCode: str, data: OrderDetailUpdate):
    logger.info(f"Updating orderdetail: order={orderNumber}, product={productCode}")
    od = db.query(OrderDetail).filter(
        OrderDetail.orderNumber == orderNumber,
        OrderDetail.productCode == productCode
    ).first()
    if not od:
        logger.warning(f"Update failed - OrderDetail not found: order={orderNumber}, product={productCode}")
        raise HTTPException(
            status_code=404,
            detail=f"OrderDetail for order '{orderNumber}' and product '{productCode}' not found"
        )
    for key, value in data.dict(exclude_unset=True).items():
        setattr(od, key, value)
    db.commit()
    db.refresh(od)
    logger.info(f"OrderDetail updated: order={orderNumber}, product={productCode}")
    return od

def delete_orderdetail(db: Session, orderNumber: int, productCode: str):
    logger.info(f"Deleting orderdetail: order={orderNumber}, product={productCode}")
    od = db.query(OrderDetail).filter(
        OrderDetail.orderNumber == orderNumber,
        OrderDetail.productCode == productCode
    ).first()
    if not od:
        logger.warning(f"Delete failed - OrderDetail not found: order={orderNumber}, product={productCode}")
        raise HTTPException(
            status_code=404,
            detail=f"OrderDetail for order '{orderNumber}' and product '{productCode}' not found"
        )
    db.delete(od)
    db.commit()
    logger.info(f"OrderDetail deleted: order={orderNumber}, product={productCode}")
    return {"message": f"OrderDetail for order '{orderNumber}' and product '{productCode}' deleted successfully"}

def get_orderdetails_by_order(db: Session, orderNumber: int):
    logger.info(f"Fetching orderdetails for order: {orderNumber}")
    ods = db.query(OrderDetail).filter(OrderDetail.orderNumber == orderNumber).all()
    logger.info(f"Found {len(ods)} orderdetails for order {orderNumber}")
    return ods

def get_orderdetails_by_product(db: Session, productCode: str):
    logger.info(f"Fetching orderdetails for product: {productCode}")
    ods = db.query(OrderDetail).filter(OrderDetail.productCode == productCode).all()
    logger.info(f"Found {len(ods)} orderdetails for product {productCode}")
    return ods