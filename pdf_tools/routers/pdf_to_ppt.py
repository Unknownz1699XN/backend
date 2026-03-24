from fastapi import APIRouter

router = APIRouter()

@router.post("/pdf-to-ppt")
async def pdf_to_ppt():
    return {"message": "PDF converted to PPT successfully"}
