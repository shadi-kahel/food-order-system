from dataclasses import dataclass, field
from typing import List
from enum import Enum

class OrderStatus(Enum):
 PENDING = "PENDING"
PREPARING = "PREPARING"
OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY"
DELIVERED = "DELIVERED"

@dataclass
class OrderItem:
    menu_item_name: str
    price: float
    quantity: int

@dataclass
class Order:
    id: int | None
    customer_id: int
    items: List[OrderItem] = field(default_factory=list)
    status: OrderStatus = OrderStatus.PENDING
    
def calculate_total(self) -> float:
    return sum(item.price * item.quantity for item in self.item)    