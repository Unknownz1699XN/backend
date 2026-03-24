from fastapi import APIRouter

router = APIRouter()

@router.post("/layout-ocr")
async def layout_ocr():
    return {"message": "Layout OCR processed successfully"}
