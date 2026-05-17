from collections.abc import Sequence
from datetime import UTC, datetime
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.business.interfaces import OrderRepositoryInterface
from app.business.order import Order, OrderStatus
from app.persistence.models import OrderModel, PaymentModel


class OrderRepository(OrderRepositoryInterface):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_orders(self) -> Sequence[Order]:
        order_models = self._session.scalars(
            select(OrderModel)
            .options(
                joinedload(OrderModel.delivery_address),
                joinedload(OrderModel.payment).joinedload(PaymentModel.currency),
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
                joinedload(OrderModel.payment).joinedload(PaymentModel.currency),
                joinedload(OrderModel.status),
            )
            .where(OrderModel.id == order_id),
        )
        if order_model is None:
            return None
        return self._to_business(order_model)

    @staticmethod
    def _to_business(order_model: OrderModel) -> Order:
        payment = order_model.payment
        return Order(
            id=order_model.id,
            status=OrderRepository._order_status(order_model),
            total_price=Decimal(order_model.total_price or 0),
            delivery_address=OrderRepository._format_address(order_model),
            created_at=OrderRepository._parse_created_at(
                order_model.created_at,
            ),
            payment_amount=(
                Decimal(payment.amount)
                if payment and payment.amount is not None
                else None
            ),
            payment_currency=payment.currency.code if payment and payment.currency else None,
            paid_at=OrderRepository._parse_optional_datetime(
                payment.paid_at if payment else None,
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

    @staticmethod
    def _parse_optional_datetime(value: str | None) -> datetime | None:
        if value is None:
            return None
        return datetime.fromisoformat(value)
