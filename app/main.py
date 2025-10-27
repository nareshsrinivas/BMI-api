# app/main.py
import logging
import uvicorn
from fastapi import FastAPI
from app.config import settings
from app.database import engine, Base
from app.routers import bmi as bmi_router

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

app = FastAPI(title="BMI CRUD API", version="1.0")

app.include_router(bmi_router.router)

@app.get("/")
async def root():
    return {"messege": "Welcome to the BMI API"}

@app.on_event("startup")
async def on_startup():
    # Create DB tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logging.info("Database tables created/ensured.")

if __name__ == "__main__":
    uvicorn.run("app.main:app", host=settings.API_HOST, port=settings.API_PORT, reload=True)
