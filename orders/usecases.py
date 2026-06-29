from models import Order
from services import OrderRepositoryInterface

# مسؤول عن تنفيذ منطق إنشاء طلب جديد
# يتحقق من صحة الطلب ثم يحفظه في قاعدة البيانات
class CreateOrderUseCase:   
    def __init__(self, order_repo: OrderRepositoryInterface):
        self.order_repo = order_repo

# ينفذ عملية إنشاء الطلب        
    def execute(self, order: Order) -> Order: 
        if not order.items:
           raise ValueError("Cannot create an empty order") 
       
        return self.order_repo.save(order)  
    
from models import OrderStatus
from services import OrderRepositoryInterface, NotificationServiceInterface

# مسؤول عن تحديث حالة الطلب وإرسال إشعار للعميل
class UpdateOrderStatusUseCase:
    def __init__(self, order_repo: OrderRepositoryInterface, 
                 notifier: NotificationServiceInterface
    ):
        self.order_repo = order_repo
        self.notifier = notifier

# ينفذ عملية تحديث حالة الطلب
    def execute(self, order_id: int, new_status: OrderStatus) -> None:
        order = self.order_repo.get_by_id(order_id)
        if not order:
            raise ValueError("Order not found")
            
        order.status = new_status
        self.order_repo.save(order)

# إنشاء رسالة للعميل بالحالة الجديدة        
        message = f"Hello, the status of your order #{order.id} is now : {new_status.value}"
        self.notifier.send_status_update(order.customer_id, message)