from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from models import Order, OrderItem, OrderStatus
from database import get_db
from services import SQLAlchemyOrderRepository, EmailNotificationService
from usecases import CreateOrderUseCase, UpdateOrderStatusUseCase 
from request import OrderCreateSchema

router = APIRouter(prefix="/orders", tags=["Orders"])
notification_service = EmailNotificationService()

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreateSchema, db: Session = Depends(get_db)):
    domain_items = [OrderItem(**item.model_dump()) for item in payload.items]
    domain_order = Order(id=None, customer_id=payload.customer_id, items=domain_items)
    
    order_repository = SQLAlchemyOrderRepository(db)
    use_case = CreateOrderUseCase(order_repository)
    
    try:
        created_order = use_case.execute(domain_order)
        return {"order_id": created_order.id, "total_price": created_order.calculate_total()}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{order_id}/status")
def update_status(order_id: int, new_status: OrderStatus, db: Session = Depends(get_db)):
    order_repository = SQLAlchemyOrderRepository(db)
    use_case = UpdateOrderStatusUseCase(order_repository, notification_service)
    
    try:
        use_case.execute(order_id, new_status)
        return {"status": "success", "message": "Order status update in DB and customer notified"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
