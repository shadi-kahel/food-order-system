from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class DBOrder(Base):
    __tablename__ = "orders"
    
id = Column(Integer, primary_key=True, index=True)
customer_id = Column(Integer, index=True)
status = Column(String, default="PENDING")

items = relationship("DBOrderItem", back_populates="order", cascade="all, delete-orphan")

class DBOrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    menu_item_name = Column(String) 
    price = Column(Float)
    quantity = Column(Integer)
    
    order = relationship("DBOrder", back_populates="items")