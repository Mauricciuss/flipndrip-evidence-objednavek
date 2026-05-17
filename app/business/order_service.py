from app.business.interfaces import OrderServiceInterface
from app.business.order import Order, OrderStatus
from app.data.interfaces import OrderRecord, OrderRepositoryInterface


class OrderService(OrderServiceInterface):
    def __init__(self, repository: OrderRepositoryInterface) -> None:
        self._repository = repository

    def list_orders(self) -> list[Order]:
        return [self._to_business(order) for order in self._repository.list_orders()]

    def get_order(self, order_id: int) -> Order | None:
        order = self._repository.get_order(order_id)
        if order is None:
            return None
        return self._to_business(order)

    @staticmethod
    def _to_business(order: OrderRecord) -> Order:
        """Convert persisted order data into a domain model."""
        return Order(
            id=order.id,
            status=OrderService._order_status(order.status),
            total_price=order.total_price,
            delivery_address=order.delivery_address,
            created_at=order.created_at,
            payment_amount=order.payment_amount,
            payment_currency=order.payment_currency,
            paid_at=order.paid_at,
        )

    @staticmethod
    def _order_status(status: str | None) -> OrderStatus:
        if status is None:
            return OrderStatus.RECEIVED
        return OrderStatus(status)
