from fastapi import APIRouter
from sqlalchemy.orm import sessionmaker
import asyncio
import time
from database import engine
from models import (Customer, Order, Product, Employee,
                    Office, Payment, OrderDetail, ProductLine)
from logger import get_logger

logger = get_logger(__name__)
router = APIRouter()

ThreadSession = sessionmaker(bind=engine)

def count_table(model):
    db = ThreadSession()
    try:
        count = db.query(model).count()
        logger.info(f"Query completed: {model.__tablename__} = {count}")
        return count
    except Exception as e:
        logger.error(f"Query failed for {model.__tablename__}: {e}")
        raise
    finally:
        db.close()

@router.get("/overall_counts")
async def get_overall_counts():
    logger.info("GET /overall_counts - Starting all concurrent queries")
    start_time = time.time()

    try:
        logger.info("Launching asyncio.gather() for all 8 tables")
        (
            customers_count,
            orders_count,
            products_count,
            employees_count,
            offices_count,
            payments_count,
            orderdetails_count,
            productlines_count
        ) = await asyncio.gather(
            asyncio.to_thread(count_table, Customer),
            asyncio.to_thread(count_table, Order),
            asyncio.to_thread(count_table, Product),
            asyncio.to_thread(count_table, Employee),
            asyncio.to_thread(count_table, Office),
            asyncio.to_thread(count_table, Payment),
            asyncio.to_thread(count_table, OrderDetail),
            asyncio.to_thread(count_table, ProductLine),
        )

        elapsed = round(time.time() - start_time, 4)
        logger.info(f"asyncio.gather() completed in {elapsed}s")

        response = {
            "customers": customers_count,
            "orders": orders_count,
            "products": products_count,
            "employees": employees_count,
            "offices": offices_count,
            "payments": payments_count,
            "orderdetails": orderdetails_count,
            "productlines": productlines_count
        }

        logger.info(f"GET /overall_counts - Success - Response: {response}")
        return response

    except Exception as e:
        logger.error(f"GET /overall_counts - Failed: {e}")
        raise