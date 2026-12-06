"""Tests for shaft calculations - verified against hand calculation.

Example: d=30mm, L=250mm, T=500Nm, G=79GPa, M=200Nm
Expected: tau=94.31 MPa, phi=0.0199 rad (1.14 deg), sigma=75.45 MPa
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engineering"))

from mechnova_engine.shaft import (
    angle_of_twist,
    bending_stress,
    factor_of_safety,
    shaft_analysis,
    shear_stress,
)


def test_shear_stress():
    assert shear_stress(500, 30) == pytest.approx(94.31, rel=1e-3)


def test_angle_of_twist():
    result = angle_of_twist(500, 250, 30, 79.0)
    assert result["phi_rad"] == pytest.approx(0.0199, rel=1e-3)
    assert result["phi_deg"] == pytest.approx(1.14, rel=1e-3)
    assert result["J_m4"] == pytest.approx(7.95e-08, rel=1e-3)


def test_bending_and_fos():
    assert bending_stress(200, 30) == pytest.approx(75.45, rel=1e-3)
    assert factor_of_safety(144.34, 94.31) == pytest.approx(1.53, rel=1e-3)


def test_full_analysis():
    result = shaft_analysis(30, 250, 500, bending_moment_nm=200)
    assert result["shear_stress_mpa"] == pytest.approx(94.31, rel=1e-3)
    assert result["factor_of_safety"] == pytest.approx(1.53, rel=1e-3)


def test_invalid_input_raises():
    with pytest.raises(ValueError):
        shear_stress(500, 0)