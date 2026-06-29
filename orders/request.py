from pydantic import BaseModel
from typing import List

# يمثل بيانات عنصر واحد داخل الطلب.
# يستخدم للتحقق من صحة بيانات المنتج القادمة من المستخدم.
class ItemSchema(BaseModel):
    menu_item_name: str
    price: float
    quantity: int

# يمثل البيانات المطلوبة لإنشاء طلب جديد.
# يحتوي على رقم العميل وقائمة المنتجات التي يرغب بطلبها.
class OrderCreateSchema(BaseModel):
    customer_id: int
    items: List[ItemSchema]