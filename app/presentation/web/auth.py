from urllib.parse import parse_qs

from fastapi import APIRouter, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response

from app.business.authentication import authenticate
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
async def login_form(request: Request) -> Response:
    form = parse_qs((await request.body()).decode())
    result = authenticate(
        form.get("username", [""])[0],
        form.get("password", [""])[0],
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
