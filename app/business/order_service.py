from app.business.interfaces import OrderRepositoryInterface, OrderServiceInterface
from app.business.order import Order


class OrderService(OrderServiceInterface):
    def __init__(self, repository: OrderRepositoryInterface) -> None:
        self._repository = repository

    def list_orders(self) -> list[Order]:
        return list(self._repository.list_orders())
