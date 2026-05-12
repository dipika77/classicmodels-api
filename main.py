from fastapi import FastAPI
from logger import get_logger

# Import all routers
from routers.customer_router import router as customer_router
from routers.product_router import router as product_router
from routers.productline_router import router as productline_router
from routers.office_router import router as office_router
from routers.employee_router import router as employee_router
from routers.order_router import router as order_router
from routers.orderdetail_router import router as orderdetail_router
from routers.payment_router import router as payment_router

# Import dashboard router
from routers.dashboard_router import router as dashboard_router

logger = get_logger(__name__)

app = FastAPI(
    title="ClassicModels API",
    description="Full REST API for ClassicModels database using FastAPI + SQLAlchemy + PostgreSQL",
    version="1.0.0"
)

# Register all routers
app.include_router(customer_router, prefix="/customers", tags=["Customers"])
app.include_router(product_router, prefix="/products", tags=["Products"])
app.include_router(productline_router, prefix="/productlines", tags=["ProductLines"])
app.include_router(office_router, prefix="/offices", tags=["Offices"])
app.include_router(employee_router, prefix="/employees", tags=["Employees"])
app.include_router(order_router, prefix="/orders", tags=["Orders"])
app.include_router(orderdetail_router, prefix="/orderdetails", tags=["OrderDetails"])
app.include_router(payment_router, prefix="/payments", tags=["Payments"])
app.include_router(dashboard_router, prefix="", tags=["Dashboard"])

logger.info("ClassicModels API started")