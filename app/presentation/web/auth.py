from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response

from app.business.interfaces import AuthenticationServiceInterface
from app.dependencies import get_authentication_service
from app.presentation.web.forms import read_form_values
from app.presentation.web.assets import templates


router = APIRouter(tags=["web"])


@router.get("/", response_class=HTMLResponse)
async def login_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"error": None},
    )


@router.post("/login", response_class=HTMLResponse)
async def login_form(
    request: Request,
    service: AuthenticationServiceInterface = Depends(
        get_authentication_service,
    ),
) -> Response:
    form = await read_form_values(request)
    result = service.authenticate(
        form.get("username", ""),
        form.get("password", ""),
    )
    if result.success:
        return RedirectResponse(
            url="/dashboard",
            status_code=status.HTTP_303_SEE_OTHER,
        )

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"error": result.message},
        status_code=status.HTTP_401_UNAUTHORIZED,
    )


@router.get("/logout")
async def logout() -> RedirectResponse:
    return RedirectResponse(url="/")
