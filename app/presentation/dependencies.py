from fastapi import Depends
from sqlalchemy.orm import Session

from app.business.interfaces import OrderRepositoryInterface, OrderServiceInterface
from app.business.order_service import OrderService
from app.persistence.database import get_session
from app.persistence.order_repository import SqlAlchemyOrderRepository


def get_order_repository(session: Session = Depends(get_session)) -> OrderRepositoryInterface:
    return SqlAlchemyOrderRepository(session)


def get_order_service(
    repository: OrderRepositoryInterface = Depends(get_order_repository),
) -> OrderServiceInterface:
    return OrderService(repository)
