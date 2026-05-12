from abc import ABC, abstractmethod
from collections.abc import Sequence

from app.business.inventory import StockItem, StockItemDraft
from app.business.order import Order, OrderDraft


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


class OrderRepositoryInterface(ABC):
    """Interface implemented by the persistence layer."""

    @abstractmethod
    def list_orders(self) -> Sequence[Order]:
        raise NotImplementedError

    @abstractmethod
    def get_order(self, order_id: int) -> Order | None:
        raise NotImplementedError

    @abstractmethod
    def create_order(self, order: OrderDraft) -> Order:
        raise NotImplementedError

    @abstractmethod
    def update_order(self, order_id: int, order: OrderDraft) -> Order | None:
        raise NotImplementedError

    @abstractmethod
    def delete_order(self, order_id: int) -> bool:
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
    def update_stock_item(self, product_id: int, item: StockItemDraft) -> StockItem | None:
        raise NotImplementedError

    @abstractmethod
    def delete_stock_item(self, product_id: int) -> bool:
        raise NotImplementedError
