# app/crud.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete, func
from app.models import BMIRecord
from app.schemas import BMICreate, BMIUpdate
from typing import List, Tuple

# BMI category function (kept here to ensure same logic used everywhere)
def compute_bmi_and_category(weight_kg: float, height_m: float) -> Tuple[float, str]:
    bmi = weight_kg / (height_m * height_m)
    bmi_rounded = round(bmi, 2)
    if bmi < 18.5:
        cat = "Underweight"
    elif bmi < 25:
        cat = "Normal"
    elif bmi < 30:
        cat = "Overweight"
    else:
        cat = "Obese"
    return bmi_rounded, cat

async def create_bmi(db: AsyncSession, payload: BMICreate) -> BMIRecord:
    bmi_val, category = compute_bmi_and_category(payload.weight_kg, payload.height_m)
    rec = BMIRecord(
        name=payload.name,
        weight_kg=payload.weight_kg,
        height_m=payload.height_m,
        bmi=bmi_val,
        category=category,
        notes=payload.notes
    )
    db.add(rec)
    await db.commit()
    await db.refresh(rec)
    return rec

async def get_bmi(db: AsyncSession, record_id: int) -> BMIRecord | None:
    res = await db.get(BMIRecord, record_id)
    return res

async def list_bmis(db: AsyncSession, page: int = 1, size: int = 20):
    offset = (page - 1) * size
    stmt = select(BMIRecord).order_by(BMIRecord.created_at.desc()).offset(offset).limit(size)
    rows = (await db.execute(stmt)).scalars().all()
    total_stmt = select(func.count()).select_from(BMIRecord)
    total = (await db.execute(total_stmt)).scalar_one()
    return rows, total

async def update_bmi(db: AsyncSession, record_id: int, payload: BMIUpdate) -> BMIRecord | None:
    rec = await db.get(BMIRecord, record_id)
    if not rec:
        return None
    updated = False
    if payload.name is not None:
        rec.name = payload.name
        updated = True
    if payload.weight_kg is not None:
        rec.weight_kg = payload.weight_kg
        updated = True
    if payload.height_m is not None:
        rec.height_m = payload.height_m
        updated = True
    if payload.notes is not None:
        rec.notes = payload.notes
        updated = True
    if updated:
        # recompute BMI if weight or height changed
        if payload.weight_kg is not None or payload.height_m is not None:
            rec.bmi, rec.category = compute_bmi_and_category(rec.weight_kg, rec.height_m)
        await db.commit()
        await db.refresh(rec)
    return rec

async def delete_bmi(db: AsyncSession, record_id: int) -> bool:
    rec = await db.get(BMIRecord, record_id)
    if not rec:
        return False
    await db.delete(rec)
    await db.commit()
    return True

