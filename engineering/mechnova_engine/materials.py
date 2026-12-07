"""Material property data and basic material calculations."""

from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class Material:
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


MATERIALS = [
    Material(
        "mild-steel-1018", "Mild Steel AISI 1018", "Steel", 250.0, 400.0,
        200.0, 7850.0, 50.0, 0.30, "General purpose, weldable",
    ),
    Material(
        "medium-carbon-en8", "Medium Carbon Steel EN8 / AISI 1040", "Steel",
        350.0, 520.0, 200.0, 7850.0, 50.0, 0.30,
        "Shafts, gears - normalized",
    ),
    Material(
        "alloy-steel-en24", "Alloy Steel EN24 / AISI 4340 (Q&T)", "Steel",
        860.0, 1080.0, 200.0, 7850.0, 44.0, 0.30,
        "High strength shafts, quenched & tempered",
    ),
    Material(
        "high-carbon-1095", "High Carbon Steel AISI 1095", "Steel", 460.0,
        760.0, 200.0, 7850.0, 49.0, 0.30, "Springs, cutting tools",
    ),
    Material(
        "stainless-304", "Stainless Steel 304", "Stainless Steel", 215.0,
        505.0, 193.0, 8000.0, 16.0, 0.29,
        "Corrosion resistant, food grade",
    ),
    Material(
        "stainless-316", "Stainless Steel 316", "Stainless Steel", 205.0,
        515.0, 193.0, 8000.0, 16.0, 0.30, "Marine / chemical, Mo added",
    ),
    Material(
        "aluminium-6061", "Aluminium 6061-T6", "Aluminium", 275.0, 310.0,
        69.0, 2700.0, 167.0, 0.33,
        "Most common structural aluminium",
    ),
    Material(
        "aluminium-7075", "Aluminium 7075-T6", "Aluminium", 503.0, 572.0,
        72.0, 2810.0, 130.0, 0.33, "Aerospace, high strength",
    ),
    Material(
        "cast-aluminium-a356", "Cast Aluminium A356-T6", "Aluminium", 185.0,
        234.0, 72.0, 2680.0, 151.0, 0.33,
        "Castings, automotive parts",
    ),
    Material(
        "grey-cast-iron-fg200", "Grey Cast Iron FG200", "Cast Iron", 140.0,
        200.0, 100.0, 7200.0, 50.0, 0.26,
        "No distinct yield - 0.2% proof approx, machine beds",
    ),
    Material(
        "ductile-iron-sg500", "Ductile Iron SG500/7", "Cast Iron", 320.0,
        500.0, 169.0, 7100.0, 36.0, 0.28,
        "Pipes, crankshafts, gears",
    ),
    Material(
        "copper-c11000", "Copper C11000 (Annealed)", "Copper", 69.0, 220.0,
        117.0, 8940.0, 391.0, 0.34,
        "Electrical, heat exchangers",
    ),
    Material(
        "brass-c36000", "Brass C36000", "Copper Alloy", 140.0, 340.0, 97.0,
        8500.0, 115.0, 0.34, "Free-machining, fittings",
    ),
    Material(
        "phosphor-bronze", "Phosphor Bronze C51000", "Copper Alloy", 170.0,
        380.0, 110.0, 8800.0, 84.0, 0.34, "Bearings, springs, gears",
    ),
    Material(
        "titanium-ti6al4v", "Titanium Ti-6Al-4V", "Titanium", 880.0, 950.0,
        114.0, 4430.0, 7.0, 0.34,
        "Aerospace, implants - high strength, light",
    ),
]


def list_materials() -> list[Material]:
    """Return a shallow copy of the material catalog."""
    return MATERIALS.copy()


def get_material(material_id: str) -> Material:
    """Find a material by its case-insensitive ID."""
    normalized_id = material_id.casefold()
    for material in MATERIALS:
        if material.id.casefold() == normalized_id:
            return material
    raise KeyError(material_id)


def allowable_shear_mpa(material: Material) -> float:
    """Estimate allowable shear stress using the von Mises criterion."""
    return material.yield_mpa / sqrt(3)
