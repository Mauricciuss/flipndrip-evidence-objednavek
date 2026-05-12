from fastapi import APIRouter, Depends

from app.business.interfaces import InventoryServiceInterface
from app.presentation.dependencies import get_inventory_service
from app.presentation.schemas import StockItemResponse


router = APIRouter(tags=["stock"])


@router.get("/stock", response_model=list[StockItemResponse])
def list_stock_items(
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> list[StockItemResponse]:
    return [
        StockItemResponse.from_business(item)
        for item in service.list_stock_items()
    ]
