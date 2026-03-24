from fastapi import FastAPI
from image_tools import image_router
from pdf_tools import pdf_router
from ocr_tools import ocr_router
from ai_layout import layout_router

app = FastAPI(title="Manus Backend API", version="1.0.0")

# Include routers
app.include_router(image_router, prefix="/api/v1")
app.include_router(pdf_router, prefix="/api/v1")
app.include_router(ocr_router, prefix="/api/v1")
app.include_router(layout_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Backend API. Visit /docs for API documentation."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=1312)
