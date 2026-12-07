"""Tests for shaft PDF report generation."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engineering"))

from mechnova_engine.report import generate_shaft_report
from mechnova_engine.shaft import shaft_analysis


def test_shaft_report_is_pdf():
    inputs = {
        "diameter_mm": 30,
        "length_mm": 250,
        "torque_nm": 500,
        "bending_moment_nm": 200,
        "shear_modulus_gpa": 79,
        "allowable_shear_mpa": 144.34,
    }
    results = shaft_analysis(30, 250, 500, bending_moment_nm=200)

    report = generate_shaft_report("Mild Steel AISI 1018", inputs, results)

    assert report.startswith(b"%PDF")
    assert len(report) > 1000
