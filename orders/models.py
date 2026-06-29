from dataclasses import dataclass, field
from typing import List
from enum import Enum

# يمثل الحالات المختلفة التي يمكن أن يمر بها الطلب
class OrderStatus(Enum):
 PENDING = "PENDING"
PREPARING = "PREPARING"
OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY"
DELIVERED = "DELIVERED"

# يمثل عنصرًا واحدًا داخل الطلب
# يحتوي على اسم الصنف وسعره والكمية المطلوبة
@dataclass
class OrderItem:
    menu_item_name: str
    price: float
    quantity: int

# يمثل الطلب بالكامل
# يحتوي على رقم الطلب، ورقم العميل، وقائمة الأصناف، وحالة الطلب
@dataclass
class Order:
    id: int | None
    customer_id: int
    items: List[OrderItem] = field(default_factory=list)
    status: OrderStatus = OrderStatus.PENDING
    
    # يحسب التكلفة الإجمالية للطلب
def calculate_total(self) -> float:
    return sum(item.price * item.quantity for item in self.item)    