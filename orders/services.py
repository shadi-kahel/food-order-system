from sqlalchemy.orm import Session
from abc import ABC, abstractmethod
from models import Order

# واجهة (Interface) خاصة بالتعامل مع الطلبات.
# تحدد العمليات التي يجب أن يوفرها أي Repository.
class OrderRepositoryInterface(ABC):
    # حفظ طلب جديد أو تحديث طلب موجود
    @abstractmethod
    def save(self, order: Order) -> Order:
        pass

# البحث عن طلب بواسطة رقمه
    @abstractmethod
    def get_by_id(self, order_id: int) -> Order | None:
        pass

# واجهة (Interface) خاصة بخدمة الإشعارات.
# أي خدمة إشعارات يجب أن تطبق هذه الدالة.
class NotificationServiceInterface(ABC):
    @abstractmethod
    def send_status_update(self, customer_id: int, message: str) -> None:
        pass
    
from models import Order, OrderItem, OrderStatus
from orm_model import DBOrder, DBOrderItem

# تنفيذ واجهة OrderRepository باستخدام SQLAlchemy.
# مسؤول عن حفظ واسترجاع الطلبات من قاعدة البيانات.
class SQLAlchemyOrderRepository(OrderRepositoryInterface):
    def __init__(self, db: Session):
        self.db = db

# حفظ طلب جديد أو تحديث طلب موجود
    def save(self, order: Order) -> Order:
        if order.id is None:
            db_order = DBOrder(customer_id=order.customer_id, 
                               status=order.status.value
        )
            db_order.items = [
                DBOrderItem(menu_item_name=item.menu_item_name, 
                            price=item.price, quantity=item.quantity
        )
                for item in order.items
            ]
            self.db.add(db_order) 
            self.db.commit()   
            self.db.refresh(db_order)
            order.id = db_order.id
            
# إذا كان الطلب موجودًا مسبقًا، يتم تحديث حالته            
        else:
            db_order = self.db.query(DBOrder).filter(DBOrder.id == order.id).first()
            if db_order:
                db_order.status = order.status.value
                self.db.commit()
        return order    

# البحث عن طلب باستخدام رقمه    
    def get_by_id(self, order_id: int) -> Order | None:
        db_order = self.db.query(DBOrder).filter(DBOrder.id == order_id).first()
        if not db_order:
            return None 

# تحويل عناصر قاعدة البيانات إلى عناصر Domain        
        domain_items = [
            OrderItem(menu_item_name=item.menu_item_name, price=item.price, quantity=item.quantity)
            for item in db_order.items
        ]
# إنشاء وإرجاع كائن Order الخاص بالـ Domain        
        return Order(
            id=db_order.id,
            customer_id=db_order.customer_id,
            items=domain_items,
            status=OrderStatus(db_order.status)
        )

        