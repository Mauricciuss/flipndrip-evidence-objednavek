from decimal import Decimal

from fastapi import APIRouter, Depends

from app.business.interfaces import InventoryServiceInterface
from app.dependencies import get_inventory_service
from app.presentation.compatibility.schemas import (
    AddProductRequest,
    ApiResponse,
    RestockRequest,
)
from app.presentation.view_models import ProductView


router = APIRouter(tags=["compatibility"])


@router.get("/api/zbozi", response_model=list[ProductView])
def api_zbozi(
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> list[ProductView]:
    return [ProductView.from_business(item) for item in service.list_stock_items()]


@router.post("/api/zbozi", response_model=ApiResponse)
async def api_add_product(
    payload: AddProductRequest,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> ApiResponse:
    if not payload.nazev or payload.cena < 0 or payload.skladem < 0:
        return ApiResponse(success=False, message="Neplatné parametry")
    service.create_stock_item(
        name=payload.nazev,
        size=payload.velikost,
        price=Decimal(payload.cena),
        quantity=payload.skladem,
    )
    return ApiResponse(success=True, message="Produkt byl přidán")


@router.post("/api/zbozi/restock", response_model=ApiResponse)
async def api_restock_product(
    payload: RestockRequest,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> ApiResponse:
    if payload.product_id <= 0 or payload.quantity <= 0:
        return ApiResponse(success=False, message="Neplatné parametry")
    item = service.restock_stock_item(payload.product_id, payload.quantity)
    if item is None:
        return ApiResponse(success=False, message="Produkt nebyl nalezen")
    return ApiResponse(success=True, message="Produkt byl naskladněn")
