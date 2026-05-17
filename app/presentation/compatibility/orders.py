from fastapi import APIRouter, Depends

from app.business.interfaces import OrderServiceInterface
from app.presentation.dependencies import get_order_service
from app.presentation.view_models import OrderView


router = APIRouter(tags=["compatibility"])


@router.get("/api/objednavky", response_model=list[OrderView])
def api_objednavky(
    service: OrderServiceInterface = Depends(get_order_service),
) -> list[OrderView]:
    return [OrderView.from_business(order) for order in service.list_orders()]
