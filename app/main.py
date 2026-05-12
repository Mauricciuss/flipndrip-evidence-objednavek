from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import get_settings
from app.persistence.database import create_database
from app.presentation.health import router as health_router
from app.presentation.orders import router as orders_router
from app.presentation.stock import router as stock_router


settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_database()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(health_router)
app.include_router(orders_router)
app.include_router(stock_router)
