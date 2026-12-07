"""Tests for the material property catalog."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engineering"))

from mechnova_engine.materials import (
    allowable_shear_mpa,
    get_material,
    list_materials,
)


def test_count_is_15():
    assert len(list_materials()) == 15


def test_all_values_valid():
    for material in list_materials():
        assert material.yield_mpa > 0
        assert material.uts_mpa > material.yield_mpa
        assert material.elastic_modulus_gpa > 0
        assert material.density_kg_m3 > 0


def test_aluminium_6061():
    material = get_material("aluminium-6061")
    assert material.yield_mpa == 275
    assert material.uts_mpa == 310
    assert material.elastic_modulus_gpa == 69


def test_allowable_shear_mild_steel():
    material = get_material("mild-steel-1018")
    assert allowable_shear_mpa(material) == pytest.approx(144.34, rel=1e-3)


def test_unknown_material_raises():
    with pytest.raises(KeyError):
        get_material("not-a-material")
