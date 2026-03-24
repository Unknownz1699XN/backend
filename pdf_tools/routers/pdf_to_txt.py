from fastapi import APIRouter

router = APIRouter()

@router.post("/pdf-to-txt")
async def pdf_to_txt():
    return {"message": "PDF converted to TXT successfully"}
