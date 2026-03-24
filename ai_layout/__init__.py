from fastapi import APIRouter
from .routers.detect_layout import router as detect_layout_router

layout_router = APIRouter()

layout_router.include_router(detect_layout_router, prefix="/layout", tags=["AI Layout"])
