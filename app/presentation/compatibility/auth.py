from fastapi import APIRouter, Depends

from app.dependencies import get_authentication_service
from app.interfaces import AuthenticationServiceInterface
from app.presentation.compatibility.schemas import LoginRequest, LoginResponse


router = APIRouter(tags=["compatibility"])


@router.post("/api/login", response_model=LoginResponse)
async def api_login(
    payload: LoginRequest,
    service: AuthenticationServiceInterface = Depends(
        get_authentication_service,
    ),
) -> LoginResponse:
    result = service.authenticate(payload.username, payload.password)
    return LoginResponse(success=result.success, message=result.message)
