from fastapi import Depends
from sqlalchemy.orm import Session

from app.business.interfaces import (
    InventoryRepositoryInterface,
    InventoryServiceInterface,
    OrderRepositoryInterface,
    OrderServiceInterface,
)
from app.business.inventory_service import InventoryService
from app.business.order_service import OrderService
from app.persistence.database import get_session
from app.persistence.inventory_repository import SqlAlchemyInventoryRepository
from app.persistence.order_repository import SqlAlchemyOrderRepository


def get_order_repository(session: Session = Depends(get_session)) -> OrderRepositoryInterface:
    return SqlAlchemyOrderRepository(session)


def get_order_service(
    repository: OrderRepositoryInterface = Depends(get_order_repository),
) -> OrderServiceInterface:
    return OrderService(repository)


def get_inventory_repository(
    session: Session = Depends(get_session),
) -> InventoryRepositoryInterface:
    return SqlAlchemyInventoryRepository(session)


def get_inventory_service(
    repository: InventoryRepositoryInterface = Depends(get_inventory_repository),
) -> InventoryServiceInterface:
    return InventoryService(repository)
