from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, Response

from app.business.interfaces import OrderServiceInterface
from app.presentation.dependencies import get_order_service
from app.presentation.view_models import OrderView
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
