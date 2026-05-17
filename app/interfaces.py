"""Cross-layer contracts kept outside concrete application layers.

Service interfaces describe what presentation code may ask from business logic.
Repository interfaces describe what business logic may ask from persistence.
Keeping both groups here makes the dependency direction explicit without making
one concrete layer own the contract of another concrete layer.
"""

from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.business.authentication import AuthenticationResult
from app.business.inventory import StockItem, Warehouse, WarehouseStockItem
from app.business.order import Order


# =============================================================================
# Presentation -> Business contracts
# =============================================================================


class AuthenticationServiceInterface(ABC):
    """Boundary for authentication use cases consumed by presentation code."""

    @abstractmethod
    def authenticate(self, username: str, password: str) -> AuthenticationResult:
        raise NotImplementedError


class OrderServiceInterface(ABC):
    """Boundary for order use cases consumed by presentation code."""

    @abstractmethod
    def list_orders(self) -> list[Order]:
        raise NotImplementedError

    @abstractmethod
    def get_order(self, order_id: int) -> Order | None:
        raise NotImplementedError


class InventoryServiceInterface(ABC):
    """Boundary for inventory use cases consumed by presentation code."""

    @abstractmethod
    def list_stock_items(self) -> list[StockItem]:
        raise NotImplementedError

    @abstractmethod
    def list_warehouses(self) -> list[Warehouse]:
        raise NotImplementedError

    @abstractmethod
    def list_warehouse_stock_items(self) -> list[WarehouseStockItem]:
        raise NotImplementedError

    @abstractmethod
    def get_stock_item(self, product_id: int) -> StockItem | None:
        raise NotImplementedError

    @abstractmethod
    def create_stock_item(
        self,
        name: str,
        size: str | None,
        price: Decimal,
        quantity: int,
        warehouse_id: int | None = None,
    ) -> StockItem:
        raise NotImplementedError

    @abstractmethod
    def restock_stock_item(
        self,
        product_id: int,
        quantity: int,
        warehouse_id: int | None = None,
    ) -> StockItem | None:
        raise NotImplementedError


# =============================================================================
# Business -> Persistence contracts
# =============================================================================


@dataclass(frozen=True)
class OrderRecord:
    """Transport shape returned by order repositories to business services."""

    id: int
    status: str | None
    total_price: Decimal
    delivery_address: str
    created_at: datetime
    payment_amount: Decimal | None
    payment_currency: str | None
    paid_at: datetime | None


@dataclass(frozen=True)
class StockItemRecord:
    """Transport shape returned by inventory repositories to business services."""

    id: int
    name: str
    category: str | None
    manufacturer: str | None
    size: str | None
    price: Decimal
    stocked_quantity: int


@dataclass(frozen=True)
class WarehouseRecord:
    """Transport shape returned by warehouse repositories to business services."""

    id: int
    name: str


@dataclass(frozen=True)
class WarehouseStockItemRecord:
    """Stock item quantity scoped to one warehouse."""

    warehouse: WarehouseRecord
    item: StockItemRecord


class AuthenticationRepositoryInterface(ABC):
    """Data-layer contract for credential lookup.

    The current implementation uses the database, but another adapter can
    replace it if it preserves the same credential-matching semantics.
    """

    @abstractmethod
    def credentials_match(self, username: str, password: str) -> bool:
        raise NotImplementedError


class OrderRepositoryInterface(ABC):
    """Data-layer contract for reading orders.

    Business code can keep this interface while the underlying data layer is
    swapped, provided the same records and lookup behavior are preserved.
    """

    @abstractmethod
    def list_orders(self) -> Sequence[OrderRecord]:
        raise NotImplementedError

    @abstractmethod
    def get_order(self, order_id: int) -> OrderRecord | None:
        raise NotImplementedError


class InventoryRepositoryInterface(ABC):
    """Data-layer contract for stock reads and writes.

    A different persistence adapter may implement this contract without leaking
    its storage details into the business layer.
    """

    @abstractmethod
    def list_stock_items(self) -> Sequence[StockItemRecord]:
        raise NotImplementedError

    @abstractmethod
    def list_warehouses(self) -> Sequence[WarehouseRecord]:
        raise NotImplementedError

    @abstractmethod
    def list_warehouse_stock_items(self) -> Sequence[WarehouseStockItemRecord]:
        raise NotImplementedError

    @abstractmethod
    def get_stock_item(self, product_id: int) -> StockItemRecord | None:
        raise NotImplementedError

    @abstractmethod
    def create_stock_item(
        self,
        name: str,
        category_id: int | None,
        manufacturer_id: int | None,
        size: str | None,
        price: Decimal,
    ) -> StockItemRecord:
        raise NotImplementedError

    @abstractmethod
    def restock_stock_item(
        self,
        product_id: int,
        quantity: int,
        warehouse_id: int | None = None,
    ) -> StockItemRecord | None:
        raise NotImplementedError
