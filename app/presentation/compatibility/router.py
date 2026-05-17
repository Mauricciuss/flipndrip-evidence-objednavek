"""Aggregate the original Czech `/api/*` contract in one boundary."""

from fastapi import APIRouter

from app.presentation.compatibility.auth import router as auth_router
from app.presentation.compatibility.orders import router as orders_router
from app.presentation.compatibility.stock import router as stock_router


router = APIRouter()
router.include_router(auth_router)
router.include_router(orders_router)
router.include_router(stock_router)
