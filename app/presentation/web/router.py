"""Aggregate the server-rendered HTML routes in one boundary."""

from fastapi import APIRouter

from app.presentation.web.auth import router as auth_router
from app.presentation.web.dashboard import router as dashboard_router
from app.presentation.web.orders import router as orders_router
from app.presentation.web.stock import router as stock_router


router = APIRouter()
router.include_router(auth_router)
router.include_router(dashboard_router)
router.include_router(orders_router)
router.include_router(stock_router)
