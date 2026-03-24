from fastapi import APIRouter

router = APIRouter()

@router.post("/khmer-ocr")
async def khmer_ocr():
    return {"message": "Khmer OCR processed successfully"}
