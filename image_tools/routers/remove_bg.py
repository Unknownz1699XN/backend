from fastapi import APIRouter

router = APIRouter()

@router.post("/remove-bg")
async def remove_bg():
    return {"message": "Background removed successfully"}
