from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models import Customer
from schemas.customer_schemas import CustomerCreate, CustomerUpdate
from logger import get_logger

logger = get_logger(__name__)

def get_customers(db: Session, skip: int = 0, limit: int = 100):
    logger.info(f"Fetching customers - skip: {skip}, limit: {limit}")
    customers = db.query(Customer).offset(skip).limit(limit).all()
    logger.info(f"Fetched {len(customers)} customers")
    return customers

def get_customer(db: Session, customerNumber: int):
    logger.info(f"Fetching customer: {customerNumber}")
    customer = db.query(Customer).filter(
        Customer.customerNumber == customerNumber
    ).first()
    if not customer:
        logger.warning(f"Customer not found: {customerNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Customer '{customerNumber}' not found"
        )
    return customer

def create_customer(db: Session, data: CustomerCreate):
    logger.info(f"Creating customer: {data.customerName}")
    try:
        # Get max customerNumber and increment
        max_num = db.query(Customer.customerNumber).order_by(
            Customer.customerNumber.desc()
        ).first()
        new_number = (max_num[0] + 1) if max_num else 1
        customer = Customer(customerNumber=new_number, **data.dict())
        db.add(customer)
        db.commit()
        db.refresh(customer)
        logger.info(f"Customer created: {customer.customerNumber}")
        return customer
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError creating customer: {e}")
        raise HTTPException(
            status_code=422,
            detail="Invalid salesRepEmployeeNumber — employee does not exist"
        )

def update_customer(db: Session, customerNumber: int, data: CustomerUpdate):
    logger.info(f"Updating customer: {customerNumber}")
    customer = db.query(Customer).filter(
        Customer.customerNumber == customerNumber
    ).first()
    if not customer:
        logger.warning(f"Update failed - Customer not found: {customerNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Customer '{customerNumber}' not found"
        )
    try:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(customer, key, value)
        db.commit()
        db.refresh(customer)
        logger.info(f"Customer updated: {customerNumber}")
        return customer
    except IntegrityError as e:
        db.rollback()
        logger.error(f"IntegrityError updating customer: {e}")
        raise HTTPException(
            status_code=422,
            detail="Invalid salesRepEmployeeNumber — employee does not exist"
        )

def delete_customer(db: Session, customerNumber: int):
    logger.info(f"Deleting customer: {customerNumber}")
    customer = db.query(Customer).filter(
        Customer.customerNumber == customerNumber
    ).first()
    if not customer:
        logger.warning(f"Delete failed - Customer not found: {customerNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Customer '{customerNumber}' not found"
        )
    try:
        db.delete(customer)
        db.commit()
        logger.info(f"Customer deleted: {customerNumber}")
        return {"message": f"Customer '{customerNumber}' deleted successfully"}
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Delete failed - orders or payments still reference this customer: {e}")
        raise HTTPException(
            status_code=409,
            detail=f"Cannot delete customer '{customerNumber}' — orders or payments still reference it"
        )

def get_customer_orders(db: Session, customerNumber: int):
    logger.info(f"Fetching orders for customer: {customerNumber}")
    customer = db.query(Customer).filter(
        Customer.customerNumber == customerNumber
    ).first()
    if not customer:
        logger.warning(f"Customer not found: {customerNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Customer '{customerNumber}' not found"
        )
    return customer.orders

def get_customer_payments(db: Session, customerNumber: int):
    logger.info(f"Fetching payments for customer: {customerNumber}")
    customer = db.query(Customer).filter(
        Customer.customerNumber == customerNumber
    ).first()
    if not customer:
        logger.warning(f"Customer not found: {customerNumber}")
        raise HTTPException(
            status_code=404,
            detail=f"Customer '{customerNumber}' not found"
        )
    return customer.payments

def count_customers(db: Session):
    logger.info("Counting customers")
    count = db.query(Customer).count()
    logger.info(f"Total customers: {count}")
    return count