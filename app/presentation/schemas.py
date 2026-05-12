from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel

from app.business.order import Order, OrderStatus


class OrderResponse(BaseModel):
    id: int
    status: OrderStatus
    total_price: Decimal
    delivery_address: str
    created_at: datetime

    @classmethod
    def from_business(cls, order: Order) -> "OrderResponse":
        return cls(
            id=order.id,
            status=order.status,
            total_price=order.total_price,
            delivery_address=order.delivery_address,
            created_at=order.created_at,
        )
