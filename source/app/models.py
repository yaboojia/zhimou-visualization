from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class Category(Base):
    __tablename__ = 'category'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    parent_id = Column(Integer, default=0)
    create_time = Column(DateTime, default=datetime.now)
    update_time = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    products = relationship('Product', back_populates='category')


class Product(Base):
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(200), nullable=False)
    category_id = Column(Integer, ForeignKey('category.id'))
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    status = Column(Integer, default=1)
    create_time = Column(DateTime, default=datetime.now)
    update_time = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    category = relationship('Category', back_populates='products')
    sale_records = relationship('SaleRecord', back_populates='product')


class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), nullable=False, unique=True)
    phone = Column(String(20))
    email = Column(String(100))
    gender = Column(Integer, default=0)
    city = Column(String(50))
    register_time = Column(DateTime, default=datetime.now)

    orders = relationship('Order', back_populates='user')


class Region(Base):
    __tablename__ = 'region'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    code = Column(String(20))
    parent_id = Column(Integer, default=0)
    level = Column(Integer, default=1)

    orders = relationship('Order', back_populates='region')


class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_no = Column(String(50), nullable=False, unique=True)
    user_id = Column(Integer, ForeignKey('user.id'))
    total_amount = Column(Float, nullable=False)
    pay_amount = Column(Float)
    status = Column(Integer, default=0)
    region_id = Column(Integer, ForeignKey('region.id'))
    create_time = Column(DateTime, default=datetime.now)
    pay_time = Column(DateTime)

    user = relationship('User', back_populates='orders')
    region = relationship('Region', back_populates='orders')
    sale_records = relationship('SaleRecord', back_populates='order')


class SaleRecord(Base):
    __tablename__ = 'sale_record'
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    product_id = Column(Integer, ForeignKey('product.id'))
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)
    create_time = Column(DateTime, default=datetime.now)

    order = relationship('Order', back_populates='sale_records')
    product = relationship('Product', back_populates='sale_records')
