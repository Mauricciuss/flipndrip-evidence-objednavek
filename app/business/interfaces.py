from abc import ABC, abstractmethod
from collections.abc import Sequence

from app.business.order import Order


class OrderServiceInterface(ABC):
    """Interface used by the presentation layer."""

    @abstractmethod
    def list_orders(self) -> list[Order]:
        raise NotImplementedError


class OrderRepositoryInterface(ABC):
    """Interface implemented by the persistence layer."""

    @abstractmethod
    def list_orders(self) -> Sequence[Order]:
        raise NotImplementedError
