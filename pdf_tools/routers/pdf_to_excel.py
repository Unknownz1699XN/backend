from fastapi import APIRouter

router = APIRouter()

@router.post("/pdf-to-excel")
async def pdf_to_excel():
    return {"message": "PDF converted to Excel successfully"}
