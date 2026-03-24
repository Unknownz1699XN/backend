from fastapi import APIRouter

router = APIRouter()

@router.post("/detect-layout")
async def detect_layout():
    return {"message": "Layout detected successfully"}
