from fastapi import APIRouter

from app.business.authentication import authenticate
from app.presentation.compatibility.schemas import LoginRequest, LoginResponse


router = APIRouter(tags=["compatibility"])


@router.post("/api/login", response_model=LoginResponse)
async def api_login(payload: LoginRequest) -> LoginResponse:
    result = authenticate(payload.username, payload.password)
    return LoginResponse(success=result.success, message=result.message)
