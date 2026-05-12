from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from enum import Enum


class OrderStatus(str, Enum):
    CREATED = "created"
    ACCEPTED = "accepted"
    CANCELLED = "cancelled"
    ASSIGNED = "assigned"
    DELIVERING = "delivering"
    FINISHED = "finished"


@dataclass(frozen=True)
class Order:
    id: int
    status: OrderStatus
    total_price: Decimal
    delivery_address: str
    created_at: datetime
