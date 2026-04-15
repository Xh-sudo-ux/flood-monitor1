from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.image import router as image_router
from db.database import engine
from db.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="洪涝监测系统")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(image_router)