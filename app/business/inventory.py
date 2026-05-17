from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class StockItem:
    id: int
    name: str
    category: str | None
    manufacturer: str | None
    size: str | None
    price: Decimal
    stocked_quantity: int


@dataclass(frozen=True)
class Warehouse:
    id: int
    name: str


@dataclass(frozen=True)
class WarehouseStockItem:
    warehouse: Warehouse
    item: StockItem
