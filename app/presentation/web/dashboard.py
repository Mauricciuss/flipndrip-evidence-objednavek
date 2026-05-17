from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, Response

from app.presentation.web.assets import templates


router = APIRouter(tags=["web"])


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
    )
