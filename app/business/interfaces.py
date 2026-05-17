from abc import ABC, abstractmethod
from collections.abc import Sequence
from decimal import Decimal

from app.business.authentication import AuthenticationResult
from app.business.inventory import StockItem, StockItemDraft
from app.business.order import Order


class AuthenticationServiceInterface(ABC):
    """Interface used by the presentation layer."""

    @abstractmethod
    def authenticate(self, username: str, password: str) -> AuthenticationResult:
        raise NotImplementedError


class OrderServiceInterface(ABC):
    """Interface used by the presentation layer."""

    @abstractmethod
    def list_orders(self) -> list[Order]:
        raise NotImplementedError

    @abstractmethod
    def get_order(self, order_id: int) -> Order | None:
        raise NotImplementedError


class InventoryServiceInterface(ABC):
    """Interface used by the presentation layer."""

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


class AuthenticationRepositoryInterface(ABC):
    """Interface implemented by the persistence layer."""

    @abstractmethod
    def credentials_match(self, username: str, password: str) -> bool:
        raise NotImplementedError


class OrderRepositoryInterface(ABC):
    """Interface implemented by the persistence layer."""

    @abstractmethod
    def list_orders(self) -> Sequence[Order]:
        raise NotImplementedError

    @abstractmethod
    def get_order(self, order_id: int) -> Order | None:
        raise NotImplementedError


class InventoryRepositoryInterface(ABC):
    """Interface implemented by the persistence layer."""

    @abstractmethod
    def list_stock_items(self) -> Sequence[StockItem]:
        raise NotImplementedError

    @abstractmethod
    def get_stock_item(self, product_id: int) -> StockItem | None:
        raise NotImplementedError

    @abstractmethod
    def create_stock_item(self, item: StockItemDraft) -> StockItem:
        raise NotImplementedError

    @abstractmethod
    def restock_stock_item(
        self,
        product_id: int,
        quantity: int,
    ) -> StockItem | None:
        raise NotImplementedError
