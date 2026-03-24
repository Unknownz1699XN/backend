from fastapi import APIRouter

router = APIRouter()

@router.post("/upscale")
async def upscale():
    return {"message": "Image upscaled successfully"}
