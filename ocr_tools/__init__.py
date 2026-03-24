from fastapi import APIRouter
from .routers.khmer_ocr import router as khmer_ocr_router
from .routers.english_ocr import router as english_ocr_router
from .routers.layout_ocr import router as layout_ocr_router

ocr_router = APIRouter()

ocr_router.include_router(khmer_ocr_router, prefix="/ocr", tags=["OCR Tools"])
ocr_router.include_router(english_ocr_router, prefix="/ocr", tags=["OCR Tools"])
ocr_router.include_router(layout_ocr_router, prefix="/ocr", tags=["OCR Tools"])
