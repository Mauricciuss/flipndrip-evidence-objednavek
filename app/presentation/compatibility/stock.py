from fastapi import APIRouter, Depends

from app.business.interfaces import InventoryServiceInterface
from app.presentation.compatibility.schemas import (
    AddProductRequest,
    ApiResponse,
    RestockRequest,
)
from app.presentation.dependencies import get_inventory_service
from app.presentation.view_models import ProductView


router = APIRouter(tags=["compatibility"])


@router.get("/api/zbozi", response_model=list[ProductView])
def api_zbozi(
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> list[ProductView]:
    return [ProductView.from_business(item) for item in service.list_stock_items()]


@router.post("/api/zbozi", response_model=ApiResponse)
async def api_add_product(payload: AddProductRequest) -> ApiResponse:
    if not payload.nazev or payload.cena < 0 or payload.skladem < 0:
        return ApiResponse(success=False, message="Neplatné parametry")
    # TODO: vlozeni produktu do databaze
    return ApiResponse(success=True, message="Produkt byl přidán")


@router.post("/api/zbozi/restock", response_model=ApiResponse)
async def api_restock_product(payload: RestockRequest) -> ApiResponse:
    if payload.product_id <= 0 or payload.quantity <= 0:
        return ApiResponse(success=False, message="Neplatné parametry")
    # TODO: naskladneni produktu v databazi
    return ApiResponse(success=True, message="Produkt byl naskladněn")
