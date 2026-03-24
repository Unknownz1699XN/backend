from fastapi import APIRouter

router = APIRouter()

@router.post("/english-ocr")
async def english_ocr():
    return {"message": "English OCR processed successfully"}
