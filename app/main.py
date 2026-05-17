from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import get_settings
from app.persistence.database import create_database
from app.presentation.compatibility.router import router as compatibility_router
from app.presentation.health import router as health_router
from app.presentation.orders import router as orders_router
from app.presentation.stock import router as stock_router
from app.presentation.web.assets import static_files
from app.presentation.web.router import router as web_router

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_database()
    yield


def create_app() -> FastAPI:
    """Compose the application from its separate HTTP surfaces."""
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.mount("/static", static_files, name="static")
    # Keep the native API, compatibility API, and HTML frontend explicit.
    app.include_router(health_router)
    app.include_router(orders_router)
    app.include_router(stock_router)
    app.include_router(compatibility_router)
    app.include_router(web_router)
    return app


app = create_app()
