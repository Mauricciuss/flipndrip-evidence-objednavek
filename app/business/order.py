from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from enum import Enum


class OrderStatus(str, Enum):
    RECEIVED = "Přijata"
    DISPATCHED = "Expedována"
    DELIVERED = "Doručena"
    CANCELLED = "Zrušena"


@dataclass(frozen=True)
class Order:
    id: int
    status: OrderStatus
    total_price: Decimal
    delivery_address: str
    created_at: datetime
    payment_amount: Decimal | None
    payment_currency: str | None
    paid_at: datetime | None
