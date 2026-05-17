"""Contracts exposed by the business layer to presentation code.

The presentation layer depends on these service contracts instead of concrete
service classes. That keeps HTTP handlers valid even if the internal service
implementation changes, as long as the same business operations remain
available with the same meaning.
"""

from abc import ABC, abstractmethod
from decimal import Decimal

from app.business.authentication import AuthenticationResult
from app.business.inventory import StockItem
from app.business.order import Order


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
    def get_stock_item(self, product_id: int) -> StockItem | None:
        raise NotImplementedError

    @abstractmethod
    def create_stock_item(
        self,
        name: str,
        size: str | None,
        price: Decimal,
        quantity: int,
    ) -> StockItem:
        raise NotImplementedError

    @abstractmethod
    def restock_stock_item(
        self,
        product_id: int,
        quantity: int,
    ) -> StockItem | None:
        raise NotImplementedError
