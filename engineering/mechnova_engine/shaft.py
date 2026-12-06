"""Shaft design calculations - torsion, bending and factor of safety.

All inputs/outputs use SI units unless stated.
Inputs are in mm / Nm / GPa (engineer-friendly), calculations in SI.
"""

import math


def _validate_positive(value: float, name: str) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be > 0, got {value}")


def polar_moment_of_inertia(diameter_mm: float) -> float:
    """Polar moment of inertia J in m^4. J = pi * d^4 / 32."""
    _validate_positive(diameter_mm, "diameter_mm")
    d = diameter_mm / 1000.0  # mm -> m
    return math.pi * d**4 / 32.0


def shear_stress(torque_nm: float, diameter_mm: float) -> float:
    """Maximum shear stress in MPa. tau = 16 * T / (pi * d^3)."""
    _validate_positive(torque_nm, "torque_nm")
    _validate_positive(diameter_mm, "diameter_mm")
    d = diameter_mm / 1000.0
    tau_pa = 16.0 * torque_nm / (math.pi * d**3)
    return tau_pa / 1e6  # Pa -> MPa


def angle_of_twist(
    torque_nm: float, length_mm: float, diameter_mm: float, shear_modulus_gpa: float = 79.0
) -> dict:
    """Angle of twist. phi = T * L / (G * J). Returns rad and degrees."""
    _validate_positive(torque_nm, "torque_nm")
    _validate_positive(length_mm, "length_mm")
    _validate_positive(diameter_mm, "diameter_mm")
    _validate_positive(shear_modulus_gpa, "shear_modulus_gpa")
    L = length_mm / 1000.0
    G = shear_modulus_gpa * 1e9  # GPa -> Pa
    J = polar_moment_of_inertia(diameter_mm)
    phi_rad = torque_nm * L / (G * J)
    return {"phi_rad": phi_rad, "phi_deg": math.degrees(phi_rad), "J_m4": J}


def bending_stress(bending_moment_nm: float, diameter_mm: float) -> float:
    """Maximum bending stress in MPa. sigma = 32 * M / (pi * d^3)."""
    _validate_positive(bending_moment_nm, "bending_moment_nm")
    _validate_positive(diameter_mm, "diameter_mm")
    d = diameter_mm / 1000.0
    sigma_pa = 32.0 * bending_moment_nm / (math.pi * d**3)
    return sigma_pa / 1e6


def factor_of_safety(allowable_mpa: float, actual_mpa: float) -> float:
    """FoS = allowable / actual. Both must be > 0."""
    _validate_positive(allowable_mpa, "allowable_mpa")
    _validate_positive(actual_mpa, "actual_mpa")
    return allowable_mpa / actual_mpa


def shaft_analysis(
    diameter_mm: float,
    length_mm: float,
    torque_nm: float,
    bending_moment_nm: float = 0.0,
    shear_modulus_gpa: float = 79.0,
    allowable_shear_mpa: float = 144.34,
) -> dict:
    """Full shaft check in one call. Returns all results in MPa / deg."""
    twist = angle_of_twist(torque_nm, length_mm, diameter_mm, shear_modulus_gpa)
    tau = shear_stress(torque_nm, diameter_mm)
    sigma = (
        bending_stress(bending_moment_nm, diameter_mm)
        if bending_moment_nm > 0
        else 0.0
    )
    return {
        "diameter_mm": diameter_mm,
        "length_mm": length_mm,
        "torque_nm": torque_nm,
        "polar_moment_J_m4": twist["J_m4"],
        "shear_stress_mpa": tau,
        "angle_of_twist_rad": twist["phi_rad"],
        "angle_of_twist_deg": twist["phi_deg"],
        "bending_stress_mpa": sigma,
        "factor_of_safety": factor_of_safety(allowable_shear_mpa, tau),
    }