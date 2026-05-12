from collections.abc import Sequence
from datetime import UTC, datetime
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.business.interfaces import OrderRepositoryInterface
from app.business.order import Order, OrderDraft, OrderStatus
from app.persistence.models import OrderModel


class SqlAlchemyOrderRepository(OrderRepositoryInterface):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_orders(self) -> Sequence[Order]:
        order_models = self._session.scalars(
            select(OrderModel)
            .options(
                joinedload(OrderModel.delivery_address),
                joinedload(OrderModel.status),
            )
            .order_by(OrderModel.id),
        ).all()

        return [self._to_business(order_model) for order_model in order_models]

    def get_order(self, order_id: int) -> Order | None:
        order_model = self._session.scalar(
            select(OrderModel)
            .options(
                joinedload(OrderModel.delivery_address),
                joinedload(OrderModel.status),
            )
            .where(OrderModel.id == order_id),
        )
        if order_model is None:
            return None
        return self._to_business(order_model)

    def create_order(self, order: OrderDraft) -> Order:
        order_model = OrderModel(
            customer_id=order.customer_id,
            status_id=order.status_id,
            total_price=order.total_price,
            delivery_address_id=order.delivery_address_id,
            payment_id=order.payment_id,
            created_at=order.created_at.date().isoformat(),
        )
        self._session.add(order_model)
        self._session.commit()
        self._session.refresh(order_model)

        created_order = self.get_order(order_model.id)
        if created_order is None:
            raise RuntimeError("Created order could not be loaded")
        return created_order

    def update_order(self, order_id: int, order: OrderDraft) -> Order | None:
        order_model = self._session.get(OrderModel, order_id)
        if order_model is None:
            return None

        order_model.customer_id = order.customer_id
        order_model.status_id = order.status_id
        order_model.total_price = order.total_price
        order_model.delivery_address_id = order.delivery_address_id
        order_model.payment_id = order.payment_id
        order_model.created_at = order.created_at.date().isoformat()
        self._session.commit()

        return self.get_order(order_id)

    def delete_order(self, order_id: int) -> bool:
        order_model = self._session.get(OrderModel, order_id)
        if order_model is None:
            return False

        self._session.delete(order_model)
        self._session.commit()
        return True

    @staticmethod
    def _to_business(order_model: OrderModel) -> Order:
        return Order(
            id=order_model.id,
            status=SqlAlchemyOrderRepository._order_status(order_model),
            total_price=Decimal(order_model.total_price or 0),
            delivery_address=SqlAlchemyOrderRepository._format_address(order_model),
            created_at=SqlAlchemyOrderRepository._parse_created_at(
                order_model.created_at,
            ),
        )

    @staticmethod
    def _order_status(order_model: OrderModel) -> OrderStatus:
        if order_model.status is None or order_model.status.value is None:
            return OrderStatus.RECEIVED
        return OrderStatus(order_model.status.value)

    @staticmethod
    def _format_address(order_model: OrderModel) -> str:
        address = order_model.delivery_address
        if address is None:
            return ""

        street = address.street or ""
        city = address.city or ""
        postal_code = address.postal_code or ""
        city_line = " ".join(part for part in (postal_code, city) if part)
        return ", ".join(part for part in (street, city_line) if part)

    @staticmethod
    def _parse_created_at(value: str | None) -> datetime:
        if value is None:
            return datetime.now(UTC)
        return datetime.fromisoformat(value)
