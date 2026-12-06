"""Shaft Calculator API - calls the engineering core, never invents numbers."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from mechnova_engine.shaft import shaft_analysis

router = APIRouter(prefix="/api/shaft", tags=["shaft"])


class ShaftRequest(BaseModel):
    diameter_mm: float = Field(gt=0, description="Shaft diameter in mm")
    length_mm: float = Field(gt=0, description="Shaft length in mm")
    torque_nm: float = Field(gt=0, description="Torque in Nm")
    bending_moment_nm: float = Field(default=0.0, ge=0, description="Bending moment in Nm")
    shear_modulus_gpa: float = Field(default=79.0, gt=0, description="G in GPa, steel = 79")
    allowable_shear_mpa: float = Field(default=144.34, gt=0, description="Allowable shear stress in MPa")


class ShaftResponse(BaseModel):
    diameter_mm: float
    length_mm: float
    torque_nm: float
    polar_moment_J_m4: float
    shear_stress_mpa: float
    angle_of_twist_rad: float
    angle_of_twist_deg: float
    bending_stress_mpa: float
    factor_of_safety: float


@router.post("/calculate", response_model=ShaftResponse)
def calculate_shaft(data: ShaftRequest):
    try:
        return shaft_analysis(
            diameter_mm=data.diameter_mm,
            length_mm=data.length_mm,
            torque_nm=data.torque_nm,
            bending_moment_nm=data.bending_moment_nm,
            shear_modulus_gpa=data.shear_modulus_gpa,
            allowable_shear_mpa=data.allowable_shear_mpa,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/example", response_model=ShaftResponse)
def shaft_example():
    """Verified example: d=30mm, L=250mm, T=500Nm, M=200Nm, G=79GPa."""
    return shaft_analysis(30, 250, 500, bending_moment_nm=200)