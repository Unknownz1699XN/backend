from fastapi import APIRouter
from .routers.remove_bg import router as remove_bg_router
from .routers.upscale import router as upscale_router
from .routers.restore_face import router as restore_face_router

image_router = APIRouter()

image_router.include_router(remove_bg_router, prefix="/image", tags=["Image Tools"])
image_router.include_router(upscale_router, prefix="/image", tags=["Image Tools"])
image_router.include_router(restore_face_router, prefix="/image", tags=["Image Tools"])
