from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import orderdetail_crud
from schemas.orderdetail_schemas import OrderDetailCreate, OrderDetailOut, OrderDetailUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/", response_model=List[OrderDetailOut])
def list_orderdetails(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /orderdetails - skip={skip}, limit={limit}")
    return orderdetail_crud.get_orderdetails(db, skip=skip, limit=limit)

@router.get("/order/{orderNumber}", response_model=List[OrderDetailOut])
def get_orderdetails_by_order(orderNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /orderdetails/order/{orderNumber}")
    ods = orderdetail_crud.get_orderdetails_by_order(db, orderNumber)
    return ods if ods else []

@router.get("/product/{productCode}", response_model=List[OrderDetailOut])
def get_orderdetails_by_product(productCode: str, db: Session = Depends(get_db)):
    logger.info(f"GET /orderdetails/product/{productCode}")
    ods = orderdetail_crud.get_orderdetails_by_product(db, productCode)
    return ods if ods else []

@router.get("/{orderNumber}/{productCode}", response_model=OrderDetailOut)
def get_orderdetail(orderNumber: int, productCode: str, db: Session = Depends(get_db)):
    logger.info(f"GET /orderdetails/{orderNumber}/{productCode}")
    return orderdetail_crud.get_orderdetail(db, orderNumber, productCode)

@router.post("/", response_model=OrderDetailOut)
def create_orderdetail(orderdetail: OrderDetailCreate, db: Session = Depends(get_db)):
    logger.info(f"POST /orderdetails - order={orderdetail.orderNumber}, product={orderdetail.productCode}")
    return orderdetail_crud.create_orderdetail(db, orderdetail)

@router.put("/{orderNumber}/{productCode}", response_model=OrderDetailOut)
def update_orderdetail(
    orderNumber: int,
    productCode: str,
    orderdetail: OrderDetailUpdate,
    db: Session = Depends(get_db)
):
    logger.info(f"PUT /orderdetails/{orderNumber}/{productCode}")
    return orderdetail_crud.update_orderdetail(db, orderNumber, productCode, orderdetail)

@router.delete("/{orderNumber}/{productCode}")
def delete_orderdetail(orderNumber: int, productCode: str, db: Session = Depends(get_db)):
    logger.info(f"DELETE /orderdetails/{orderNumber}/{productCode}")
    return orderdetail_crud.delete_orderdetail(db, orderNumber, productCode)