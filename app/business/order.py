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


@dataclass(frozen=True)
class OrderDraft:
    customer_id: int
    status_id: int
    total_price: Decimal
    delivery_address_id: int
    payment_id: int | None
    created_at: datetime
