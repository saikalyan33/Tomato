from fastapi import FastAPI
from app.database.connection import engine, Base
from app.models.user import User
from app.routes.user import router as user_router
Base.metadata.create_all(bind=engine)
app = FastAPI(  
title="Tomato Food Delivery API",
    description="Food delivery and rider dispatch backend",
    version="1.0.0"
)
app.include_router(user_router)  


@app.get("/")
def home():
    return {
        "message": "Welcome to Tomato Backend!",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}