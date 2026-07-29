from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum
from datetime import datetime

class RoleEnum(str, Enum):
    KARYAWAN = "KARYAWAN"
    MANAGER = "MANAGER"
    HSE_ADMIN = "HSE_ADMIN"
    ADMIN = "ADMIN"

class DomainEnum(str, Enum):
    ENV = "ENV"
    SAFETY = "SAFETY"
    ENERGY = "ENERGY"

class StatusEnum(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

class UserBase(BaseModel):
    id: str
    name: str
    email: str
    role: RoleEnum
    department_id: str
    department_name: str
    level: int = 1
    xp: int = 0
    points: int = 0
    streak_days: int = 0

class AiAnalysisResult(BaseModel):
    risk_level: str
    recommended_capa: str
    estimated_energy_savings_kwh: Optional[float] = None
    estimated_co2_saved_kg: Optional[float] = None

class SubmissionCreate(BaseModel):
    user_id: str
    category_code: str
    domain: DomainEnum
    title: str
    description: str
    proof_image_url: Optional[str] = None
    location: Optional[str] = None

class SubmissionResponse(BaseModel):
    id: str
    user_id: str
    user_name: str
    category_code: str
    category_name: str
    domain: DomainEnum
    title: str
    description: str
    points_earned: int
    status: StatusEnum
    created_at: datetime
    ai_analysis: Optional[AiAnalysisResult] = None

class CarbonCalcInput(BaseModel):
    kwh_saved: float
    fuel_saved_liters: float
    paper_saved_reams: float

class CarbonCalcOutput(BaseModel):
    total_co2_avoided_kg: float
    trees_equivalent: float
    car_miles_avoided: float
