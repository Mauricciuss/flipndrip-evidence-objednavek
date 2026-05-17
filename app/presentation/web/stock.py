from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response

from app.business.interfaces import InventoryServiceInterface
from app.presentation.dependencies import get_inventory_service
from app.presentation.view_models import ProductView
from app.presentation.web.assets import templates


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
async def zbozi_restock(request: Request) -> Response:
    form = await request.form()
    product_id = form.get("product_id")
    quantity = form.get("quantity")
    try:
        int(product_id)
        int(quantity)
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    # TODO: naskladnit produkt v databazi
    return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)


@router.post("/zbozi/pridat", response_class=HTMLResponse)
async def zbozi_add(request: Request) -> Response:
    form = await request.form()
    name = form.get("nazev", "").strip()
    size = form.get("velikost", "").strip()
    price = form.get("cena", "").strip()
    quantity = form.get("skladem", "").strip()

    if not name:
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    try:
        int(price)
        int(quantity)
    except (TypeError, ValueError):
        return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)

    # TODO: vytvorit produkt v databazi
    return RedirectResponse(url="/zbozi", status_code=status.HTTP_303_SEE_OTHER)
