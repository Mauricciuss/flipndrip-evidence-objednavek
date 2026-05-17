from fastapi import APIRouter
from fastapi.responses import PlainTextResponse


router = APIRouter(tags=["health"])


@router.get("/api/health", response_class=PlainTextResponse)
def home() -> str:
    return "FlipnDrip application is running"
