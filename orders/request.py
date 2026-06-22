from pydantic import BaseModel
from typing import List

class ItemSchema(BaseModel):
    menu_item_name: str
    price: float
    quantity: int

class OrderCreateSchema(BaseModel):
    customer_id: int
    items: List[ItemSchema]