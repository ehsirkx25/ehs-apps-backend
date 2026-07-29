"""
EcoSafety Pulse - Python FastAPI Enterprise Backend Entrypoint
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from typing import List

from models import (
    UserBase, SubmissionCreate, SubmissionResponse, 
    StatusEnum, DomainEnum, CarbonCalcInput, CarbonCalcOutput
)
from services.ai_service import analyze_hazard_and_energy

app = FastAPI(
    title="EcoSafety Pulse API",
    description="Enterprise Environment, Health & Safety (EHS) and Energy Awareness Backend API",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {
        "app_name": "EcoSafety Pulse Backend API",
        "status": "online",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy", "service": "Python FastAPI Engine"}

@app.post("/api/v1/carbon/calculate", response_model=CarbonCalcOutput)
def calculate_carbon_footprint(data: CarbonCalcInput):
    co2_kwh = data.kwh_saved * 0.85
    co2_fuel = data.fuel_saved_liters * 2.31
    co2_paper = data.paper_saved_reams * 4.8
    
    total_co2 = round(co2_kwh + co2_fuel + co2_paper, 2)
    trees = round(total_co2 / 21.0, 1)
    car_miles = round(total_co2 / 0.404, 1)
    
    return CarbonCalcOutput(
        total_co2_avoided_kg=total_co2,
        trees_equivalent=trees,
        car_miles_avoided=car_miles
    )

@app.post("/api/v1/ai/assess-hazard")
def assess_hazard(title: str, description: str, category_code: str):
    res = analyze_hazard_and_energy(title, description, category_code)
    return res

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
