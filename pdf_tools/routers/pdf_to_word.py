from fastapi import APIRouter

router = APIRouter()

@router.post("/pdf-to-word")
async def pdf_to_word():
    return {"message": "PDF converted to Word successfully"}
