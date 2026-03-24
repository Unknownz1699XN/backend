from fastapi import APIRouter
from .routers.pdf_to_word import router as pdf_to_word_router
from .routers.pdf_to_excel import router as pdf_to_excel_router
from .routers.pdf_to_ppt import router as pdf_to_ppt_router
from .routers.pdf_to_txt import router as pdf_to_txt_router

pdf_router = APIRouter()

pdf_router.include_router(pdf_to_word_router, prefix="/pdf", tags=["PDF Tools"])
pdf_router.include_router(pdf_to_excel_router, prefix="/pdf", tags=["PDF Tools"])
pdf_router.include_router(pdf_to_ppt_router, prefix="/pdf", tags=["PDF Tools"])
pdf_router.include_router(pdf_to_txt_router, prefix="/pdf", tags=["PDF Tools"])
