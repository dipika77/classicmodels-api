from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import order_crud
from schemas.order_schemas import OrderCreate, OrderOut, OrderUpdate
from logger import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.get("/", response_model=List[OrderOut])
def list_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"GET /orders - skip={skip}, limit={limit}")
    return order_crud.get_orders(db, skip=skip, limit=limit)

@router.get("/customer/{customerNumber}")
def get_orders_by_customer(customerNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /orders/customer/{customerNumber}")
    orders = order_crud.get_orders_by_customer(db, customerNumber)
    return orders if orders else []

@router.get("/{orderNumber}", response_model=OrderOut)
def get_order(orderNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /orders/{orderNumber}")
    return order_crud.get_order(db, orderNumber)

@router.get("/{orderNumber}/orderdetails")
def get_order_with_orderdetails(orderNumber: int, db: Session = Depends(get_db)):
    logger.info(f"GET /orders/{orderNumber}/orderdetails")
    order = order_crud.get_order_with_orderdetails(db, orderNumber)
    return order.orderdetails if order.orderdetails else []

@router.post("/", response_model=OrderOut)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    logger.info(f"POST /orders - Creating order: {order.orderNumber}")
    return order_crud.create_order(db, order)

@router.put("/{orderNumber}", response_model=OrderOut)
def update_order(orderNumber: int, order: OrderUpdate, db: Session = Depends(get_db)):
    logger.info(f"PUT /orders/{orderNumber}")
    return order_crud.update_order(db, orderNumber, order)

@router.delete("/{orderNumber}")
def delete_order(orderNumber: int, db: Session = Depends(get_db)):
    logger.info(f"DELETE /orders/{orderNumber}")
    return order_crud.delete_order(db, orderNumber)