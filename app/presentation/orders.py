from fastapi import APIRouter, Depends

from app.business.interfaces import OrderServiceInterface
from app.presentation.dependencies import get_order_service
from app.presentation.schemas import OrderResponse


router = APIRouter(tags=["orders"])


@router.get("/orders", response_model=list[OrderResponse])
def list_orders(
    service: OrderServiceInterface = Depends(get_order_service),
) -> list[OrderResponse]:
    return [OrderResponse.from_business(order) for order in service.list_orders()]
