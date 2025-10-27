# app/routers/bmi.py
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas import BMICreate, BMIOut, ListBMIs, BMIUpdate
from app.database import get_db
import app.crud as crud

router = APIRouter(prefix="/bmi", tags=["BMI"])

@router.post("/", response_model=BMIOut, status_code=201)
async def create_bmi(payload: BMICreate, db: AsyncSession = Depends(get_db)):
    rec = await crud.create_bmi(db, payload)
    return rec

@router.get("/", response_model=ListBMIs)
async def list_bmi(page: int = Query(1, ge=1), size: int = Query(20, ge=1, le=200), db: AsyncSession = Depends(get_db)):
    rows, total = await crud.list_bmis(db, page=page, size=size)
    return {"items": rows, "total": total, "page": page, "size": size}

@router.get("/{record_id}", response_model=BMIOut)
async def get_bmi(record_id: int, db: AsyncSession = Depends(get_db)):
    rec = await crud.get_bmi(db, record_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Record not found")
    return rec

@router.put("/{record_id}", response_model=BMIOut)
async def update_bmi(record_id: int, payload: BMIUpdate, db: AsyncSession = Depends(get_db)):
    rec = await crud.update_bmi(db, record_id, payload)
    if not rec:
        raise HTTPException(status_code=404, detail="Record not found")
    return rec

@router.delete("/{record_id}", status_code=204)
async def delete_bmi(record_id: int, db: AsyncSession = Depends(get_db)):
    ok = await crud.delete_bmi(db, record_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Record not found")
    return None
