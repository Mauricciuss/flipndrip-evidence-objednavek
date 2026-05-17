from decimal import Decimal

from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response

from app.dependencies import get_inventory_service
from app.interfaces import InventoryServiceInterface
from app.presentation.view_models import (
    ProductView,
    WarehouseStockGroupView,
    WarehouseView,
)
from app.presentation.web.assets import templates
from app.presentation.web.forms import read_form_values


router = APIRouter(tags=["web"])


@router.get("/zbozi", response_class=HTMLResponse)
async def zbozi_page(
    request: Request,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> Response:
    warehouses = service.list_warehouses()
    products_by_warehouse = {warehouse.id: [] for warehouse in warehouses}
    for warehouse_stock_item in service.list_warehouse_stock_items():
        products_by_warehouse.setdefault(
            warehouse_stock_item.warehouse.id,
            [],
        ).append(ProductView.from_business(warehouse_stock_item.item))

    return templates.TemplateResponse(
        request=request,
        name="zbozi.html",
        context={
            "sklady": [
                WarehouseStockGroupView(
                    id=warehouse.id,
                    nazev=warehouse.name,
                    produkty=products_by_warehouse.get(warehouse.id, []),
                )
                for warehouse in warehouses
            ],
            "dostupne_sklady": [
                WarehouseView.from_business(warehouse)
                for warehouse in warehouses
            ],
        },
    )


@router.post("/zbozi/naskladnit", response_class=HTMLResponse)
async def zbozi_restock(
    request: Request,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> Response:
    form = await read_form_values(request)
    try:
        product_id = int(form.get("product_id", ""))
        warehouse_id = int(form.get("warehouse_id", ""))
        quantity = int(form.get("quantity", ""))
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        service.restock_stock_item(product_id, quantity, warehouse_id)
    except ValueError:
        pass
    return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)


@router.post("/zbozi/pridat", response_class=HTMLResponse)
async def zbozi_add(
    request: Request,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> Response:
    form = await read_form_values(request)
    name = form.get("nazev", "").strip()
    size = form.get("velikost", "").strip()

    if not name:
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        price = Decimal(form.get("cena", ""))
        quantity = int(form.get("skladem", ""))
        warehouse_id = int(form.get("warehouse_id", ""))
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        service.create_stock_item(name, size, price, quantity, warehouse_id)
    except ValueError:
        pass
    return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)
