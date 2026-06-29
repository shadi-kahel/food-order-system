from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# يمثل جدول الطلبات (orders) في قاعدة البيانات
class DBOrder(Base):
    __tablename__ = "orders"

# المعرف الفريد للطلب    
id = Column(Integer, primary_key=True, index=True)

# معرف العميل الذي أنشأ الطلب
customer_id = Column(Integer, index=True)

# حالة الطلب (مثل: PENDING أو DELIVERED)
status = Column(String, default="PENDING")

# العلاقة مع جدول عناصر الطلب
# كل طلب يمكن أن يحتوي على عدة عناصر (One-to-Many)
# وعند حذف الطلب يتم حذف جميع عناصره تلقائيًا
items = relationship("DBOrderItem", 
                    back_populates="order",
                    cascade="all, delete-orphan"
)

# يمثل جدول عناصر الطلب (order_items) في قاعدة البيانات
class DBOrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    menu_item_name = Column(String) 
    price = Column(Float)
    quantity = Column(Integer)
    
# العلاقة العكسية مع جدول الطلبات
# كل عنصر ينتمي إلى طلب واحد فقط (Many-to-One)
    order = relationship("DBOrder", back_populates="items")