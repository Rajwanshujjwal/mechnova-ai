"""PDF report API for shaft analysis."""

from fastapi import APIRouter, Response
from pydantic import BaseModel, Field

from mechnova_engine.report import generate_shaft_report
from mechnova_engine.shaft import shaft_analysis

router = APIRouter(prefix="/api/report", tags=["report"])


class ShaftReportRequest(BaseModel):
    diameter_mm: float = Field(gt=0, description="Shaft diameter in mm")
    length_mm: float = Field(gt=0, description="Shaft length in mm")
    torque_nm: float = Field(gt=0, description="Torque in Nm")
    bending_moment_nm: float = Field(default=0.0, ge=0, description="Bending moment in Nm")
    shear_modulus_gpa: float = Field(default=79.0, gt=0, description="G in GPa, steel = 79")
    allowable_shear_mpa: float = Field(default=144.34, gt=0, description="Allowable shear stress in MPa")
    material_name: str = "Mild Steel AISI 1018"


@router.post("/shaft")
def download_shaft_report(data: ShaftReportRequest) -> Response:
    results = shaft_analysis(
        diameter_mm=data.diameter_mm,
        length_mm=data.length_mm,
        torque_nm=data.torque_nm,
        bending_moment_nm=data.bending_moment_nm,
        shear_modulus_gpa=data.shear_modulus_gpa,
        allowable_shear_mpa=data.allowable_shear_mpa,
    )
    inputs = {
        "diameter_mm": data.diameter_mm,
        "length_mm": data.length_mm,
        "torque_nm": data.torque_nm,
        "bending_moment_nm": data.bending_moment_nm,
        "shear_modulus_gpa": data.shear_modulus_gpa,
        "allowable_shear_mpa": data.allowable_shear_mpa,
    }
    report = generate_shaft_report(data.material_name, inputs, results)
    return Response(
        content=report,
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="mechnova_shaft_report.pdf"'},
    )
