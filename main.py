from fastapi import FastAPI
from app.routes import images

app = FastAPI()

app.include_router(images.router, prefix="/images", tags=["Images"])
