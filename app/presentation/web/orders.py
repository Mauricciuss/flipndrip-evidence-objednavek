from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse, Response

from app.business.interfaces import OrderServiceInterface
from app.dependencies import get_order_service
from app.presentation.view_models import OrderDetailView, OrderView
from app.presentation.web.assets import templates


router = APIRouter(tags=["web"])


@router.get("/objednavky", response_class=HTMLResponse)
async def objednavky_page(
    request: Request,
    service: OrderServiceInterface = Depends(get_order_service),
) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="objednavky.html",
        context={
            "objednavky": [
                OrderView.from_business(order)
                for order in service.list_orders()
            ],
        },
    )


@router.get("/objednavky/{order_id}", response_class=HTMLResponse)
async def objednavka_detail_page(
    order_id: int,
    request: Request,
    service: OrderServiceInterface = Depends(get_order_service),
) -> Response:
    order = service.get_order(order_id)
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Objednávka nebyla nalezena",
        )

    return templates.TemplateResponse(
        request=request,
        name="objednavka_detail.html",
        context={"objednavka": OrderDetailView.from_business(order)},
    )
