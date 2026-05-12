from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import Order
from schemas.order_schemas import OrderCreate, OrderUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_orders(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching orders - skip: {skip}, limit: {limit}")
    orders = db.query(Order).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(orders)} orders")
    return orders

def get_order(db: Session, orderNumber: int):
    logger.info(f"Fetching order: {orderNumber}")
    order = db.query(Order).filter(Order.orderNumber == orderNumber).first()
    if not order:
        logger.warning(f"Order not found: {orderNumber}")
        raise HTTPException(status_code=404, detail=f"Order '{orderNumber}' not found")
    return order

def create_order(db: Session, data: OrderCreate):
    logger.info(f"Creating order: {data.orderNumber}")
    try:
        order = Order(**data.dict())
        db.add(order)
        db.commit()
        db.refresh(order)
        logger.info(f"Order created: {order.orderNumber}")
        return order
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating order: {e}")
        raise HTTPException(
            status_code=422,
            detail=f"Invalid customerNumber '{data.customerNumber}' — customer does not exist"
        )

def update_order(db: Session, orderNumber: int, data: OrderUpdate):
    logger.info(f"Updating order: {orderNumber}")
    order = db.query(Order).filter(Order.orderNumber == orderNumber).first()
    if not order:
        logger.warning(f"Update failed - Order not found: {orderNumber}")
        raise HTTPException(status_code=404, detail=f"Order '{orderNumber}' not found")
    try:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(order, key, value)
        db.commit()
        db.refresh(order)
        logger.info(f"Order updated: {orderNumber}")
        return order
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError updating order: {e}")
        raise HTTPException(status_code=422, detail="Invalid foreign key value")

def delete_order(db: Session, orderNumber: int):
    logger.info(f"Deleting order: {orderNumber}")
    order = db.query(Order).filter(Order.orderNumber == orderNumber).first()
    if not order:
        logger.warning(f"Delete failed - Order not found: {orderNumber}")
        raise HTTPException(status_code=404, detail=f"Order '{orderNumber}' not found")
    try:
        db.delete(order)
        db.commit()
        logger.info(f"Order deleted: {orderNumber}")
        return {"message": f"Order '{orderNumber}' deleted successfully"}
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Delete failed - orderdetails still reference this order: {e}")
        raise HTTPException(
            status_code=409,
            detail=f"Cannot delete order '{orderNumber}' — orderdetails still reference it"
        )

def get_order_with_orderdetails(db: Session, orderNumber: int):
    logger.info(f"Fetching order with orderdetails: {orderNumber}")
    order = db.query(Order).filter(Order.orderNumber == orderNumber).first()
    if not order:
        logger.warning(f"Order not found: {orderNumber}")
        raise HTTPException(status_code=404, detail=f"Order '{orderNumber}' not found")
    return order

def get_orders_by_customer(db: Session, customerNumber: int):
    logger.info(f"Fetching orders for customer: {customerNumber}")
    orders = db.query(Order).filter(Order.customerNumber == customerNumber).all()
    logger.info(f"Found {len(orders)} orders for customer {customerNumber}")
    return orders