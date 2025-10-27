# app/schemas.py
from pydantic import BaseModel, Field, conint, confloat, validator
from typing import Optional, List
from datetime import datetime

class BMICreate(BaseModel):
    name: Optional[str] = Field(None, example="Alice")
    weight_kg: confloat(gt=0) = Field(..., example=70.0)
    height_m: confloat(gt=0) = Field(..., example=1.75)
    notes: Optional[str] = Field(None, example="feels healthy")

    @validator("height_m")
    def height_m_sane(cls, v):
        if v <= 0 or v > 3:
            raise ValueError("height_m must be between 0 and 3 meters")
        return v

class BMIUpdate(BaseModel):
    name: Optional[str]
    weight_kg: Optional[confloat(gt=0)]
    height_m: Optional[confloat(gt=0)]
    notes: Optional[str]

class BMIOut(BaseModel):
    id: int
    name: Optional[str]
    weight_kg: float
    height_m: float
    bmi: float
    category: str
    notes: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True

class ListBMIs(BaseModel):
    items: List[BMIOut]
    total: int
    page: int
    size: int


