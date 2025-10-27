# app/models.py
from sqlalchemy import Column, Integer, Float, String, DateTime, func
from app.database import Base

class BMIRecord(Base):
    __tablename__ = "bmi_records"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128), nullable=True)        # optional name/label
    weight_kg = Column(Float, nullable=False)        # kg
    height_m = Column(Float, nullable=False)         # meters
    bmi = Column(Float, nullable=False, index=True)
    category = Column(String(64), nullable=False)
    notes = Column(String(512), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    