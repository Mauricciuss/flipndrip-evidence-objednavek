from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.business.interfaces import OrderRepositoryInterface
from app.business.order import Order, OrderStatus
from app.persistence.models import OrderModel


class SqlAlchemyOrderRepository(OrderRepositoryInterface):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_orders(self) -> Sequence[Order]:
        order_models = self._session.scalars(
            select(OrderModel).order_by(OrderModel.id),
        ).all()

        return [self._to_business(order_model) for order_model in order_models]

    @staticmethod
    def _to_business(order_model: OrderModel) -> Order:
        return Order(
            id=order_model.id,
            status=OrderStatus(order_model.status),
            total_price=order_model.total_price,
            delivery_address=order_model.delivery_address,
            created_at=order_model.created_at,
        )
