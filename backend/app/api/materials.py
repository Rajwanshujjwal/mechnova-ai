"""Material Explorer API."""

from dataclasses import asdict

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from mechnova_engine.materials import (
    Material,
    allowable_shear_mpa,
    get_material,
    list_materials,
)

router = APIRouter(prefix="/api/materials", tags=["materials"])


class MaterialResponse(BaseModel):
    id: str
    name: str
    category: str
    yield_mpa: float
    uts_mpa: float
    elastic_modulus_gpa: float
    density_kg_m3: float
    thermal_conductivity_w_mk: float
    poisson_ratio: float
    notes: str
    allowable_shear_mpa: float


def _material_response(material: Material) -> MaterialResponse:
    return MaterialResponse(
        **asdict(material),
        allowable_shear_mpa=round(allowable_shear_mpa(material), 2),
    )


@router.get("", response_model=list[MaterialResponse])
def materials():
    return [_material_response(material) for material in list_materials()]


@router.get("/{material_id}", response_model=MaterialResponse)
def material_by_id(material_id: str):
    try:
        material = get_material(material_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Material not found")
    return _material_response(material)
