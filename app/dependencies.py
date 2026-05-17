from fastapi import Depends
from sqlalchemy.orm import Session

from app.business.authentication_service import AuthenticationService
from app.business.interfaces import (
    AuthenticationServiceInterface,
    InventoryServiceInterface,
    OrderServiceInterface,
)
from app.business.inventory_service import InventoryService
from app.business.order_service import OrderService
from app.data.interfaces import (
    AuthenticationRepositoryInterface,
    InventoryRepositoryInterface,
    OrderRepositoryInterface,
)
from app.persistence.authentication_repository import AuthenticationRepository
from app.persistence.database import get_session
from app.persistence.inventory_repository import InventoryRepository
from app.persistence.order_repository import OrderRepository


def _get_authentication_repository(
    session: Session = Depends(get_session),
) -> AuthenticationRepositoryInterface:
    return AuthenticationRepository(session)


def get_authentication_service(
    repository: AuthenticationRepositoryInterface = Depends(
        _get_authentication_repository,
    ),
) -> AuthenticationServiceInterface:
    return AuthenticationService(repository)


def _get_order_repository(
    session: Session = Depends(get_session),
) -> OrderRepositoryInterface:
    return OrderRepository(session)


def get_order_service(
    repository: OrderRepositoryInterface = Depends(_get_order_repository),
) -> OrderServiceInterface:
    return OrderService(repository)


def _get_inventory_repository(
    session: Session = Depends(get_session),
) -> InventoryRepositoryInterface:
    return InventoryRepository(session)


def get_inventory_service(
    repository: InventoryRepositoryInterface = Depends(_get_inventory_repository),
) -> InventoryServiceInterface:
    return InventoryService(repository)
