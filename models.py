from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Text, Numeric, SmallInteger
from sqlalchemy.orm import relationship
from database import Base

# ============================================================
# PRODUCT LINES
# ============================================================
class ProductLine(Base):
    __tablename__ = "productlines"

    productLine = Column(String(50), primary_key=True)
    textDescription = Column(String(4000), nullable=True)
    htmlDescription = Column(Text, nullable=True)
    image = Column(Text, nullable=True)

    products = relationship("Product", back_populates="product_line")


# ============================================================
# PRODUCTS
# ============================================================
class Product(Base):
    __tablename__ = "products"

    productCode = Column(String(15), primary_key=True)
    productName = Column(String(70))
    productLine = Column(String(50), ForeignKey("productlines.productLine"))
    productScale = Column(String(10))
    productVendor = Column(String(50))
    productDescription = Column(Text)
    quantityInStock = Column(Integer)
    buyPrice = Column(Numeric(10, 2))
    MSRP = Column(Numeric(10, 2))

    product_line = relationship("ProductLine", back_populates="products")
    orderdetails = relationship("OrderDetail", back_populates="product")


# ============================================================
# OFFICES
# ============================================================
class Office(Base):
    __tablename__ = "offices"

    officeCode = Column(String(10), primary_key=True)
    city = Column(String(50))
    phone = Column(String(50))
    addressLine1 = Column(String(50))
    addressLine2 = Column(String(50), nullable=True)
    state = Column(String(50), nullable=True)
    country = Column(String(50))
    postalCode = Column(String(15))
    territory = Column(String(10))

    employees = relationship("Employee", back_populates="office")


# ============================================================
# EMPLOYEES
# ============================================================
class Employee(Base):
    __tablename__ = "employees"

    employeeNumber = Column(Integer, primary_key=True)
    lastName = Column(String(50))
    firstName = Column(String(50))
    extension = Column(String(10))
    email = Column(String(100))
    officeCode = Column(String(10), ForeignKey("offices.officeCode"))
    reportsTo = Column(Integer, ForeignKey("employees.employeeNumber"), nullable=True)
    jobTitle = Column(String(50))

    office = relationship("Office", back_populates="employees")
    customers = relationship("Customer", back_populates="sales_rep")
    subordinates = relationship(
        "Employee",
        backref="manager",
        remote_side=[employeeNumber]
    )


# ============================================================
# CUSTOMERS
# ============================================================
class Customer(Base):
    __tablename__ = "customers"

    customerNumber = Column(Integer, primary_key=True, index=True)
    customerName = Column(String(50))
    contactLastName = Column(String(50))
    contactFirstName = Column(String(50))
    phone = Column(String(50))
    addressLine1 = Column(String(50))
    addressLine2 = Column(String(50), nullable=True)
    city = Column(String(50))
    state = Column(String(50), nullable=True)
    postalCode = Column(String(15), nullable=True)
    country = Column(String(50))
    salesRepEmployeeNumber = Column(
        Integer,
        ForeignKey("employees.employeeNumber"),
        nullable=True
    )
    creditLimit = Column(Numeric(10, 2), nullable=True)

    sales_rep = relationship("Employee", back_populates="customers")
    orders = relationship("Order", back_populates="customer")
    payments = relationship("Payment", back_populates="customer")


# ============================================================
# ORDERS
# ============================================================
class Order(Base):
    __tablename__ = "orders"

    orderNumber = Column(Integer, primary_key=True, index=True)
    orderDate = Column(Date)
    requiredDate = Column(Date)
    shippedDate = Column(Date, nullable=True)
    status = Column(String(15))
    comments = Column(Text, nullable=True)
    customerNumber = Column(Integer, ForeignKey("customers.customerNumber"))

    customer = relationship("Customer", back_populates="orders")
    orderdetails = relationship("OrderDetail", back_populates="order")


# ============================================================
# ORDER DETAILS
# ============================================================
class OrderDetail(Base):
    __tablename__ = "orderdetails"

    orderNumber = Column(Integer, ForeignKey("orders.orderNumber"), primary_key=True)
    productCode = Column(String(15), ForeignKey("products.productCode"), primary_key=True)
    quantityOrdered = Column(Integer)
    priceEach = Column(Numeric(10, 2))
    orderLineNumber = Column(SmallInteger)

    order = relationship("Order", back_populates="orderdetails")
    product = relationship("Product", back_populates="orderdetails")


# ============================================================
# PAYMENTS
# ============================================================
class Payment(Base):
    __tablename__ = "payments"

    customerNumber = Column(
        Integer,
        ForeignKey("customers.customerNumber"),
        primary_key=True
    )
    checkNumber = Column(String(50), primary_key=True)
    paymentDate = Column(Date)
    amount = Column(Numeric(10, 2))

    customer = relationship("Customer", back_populates="payments")