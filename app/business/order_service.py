from app.business.interfaces import OrderRepositoryInterface, OrderServiceInterface
from app.business.order import Order


class OrderService(OrderServiceInterface):
    def __init__(self, repository: OrderRepositoryInterface) -> None:
        self._repository = repository

    def list_orders(self) -> list[Order]:
        return list(self._repository.list_orders())

    def get_order(self, order_id: int) -> Order | None:
        return self._repository.get_order(order_id)
