from decimal import Decimal

from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response

from app.business.interfaces import InventoryServiceInterface
from app.dependencies import get_inventory_service
from app.presentation.view_models import ProductView
from app.presentation.web.assets import templates
from app.presentation.web.forms import read_form_values


router = APIRouter(tags=["web"])


@router.get("/zbozi", response_class=HTMLResponse)
async def zbozi_page(
    request: Request,
    service: InventoryServiceInterface = Depends(get_inventory_service),
) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="zbozi.html",
        context={
            "produkty": [
                ProductView.from_business(item)
                for item in service.list_stock_items()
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
        quantity = int(form.get("quantity", ""))
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        service.restock_stock_item(product_id, quantity)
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
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        service.create_stock_item(name, size, price, quantity)
    except ValueError:
        pass
    return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)
