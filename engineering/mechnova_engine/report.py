"""PDF report generation for shaft analysis results."""

from datetime import date
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


def generate_shaft_report(material_name: str, inputs: dict, results: dict) -> bytes:
    buffer = BytesIO()
    document = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=0.65 * inch,
        leftMargin=0.65 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
    )
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Brand",
            parent=styles["Title"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#0f2a44"),
            fontSize=22,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Tagline",
            parent=styles["Normal"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#555555"),
            spaceAfter=16,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SectionHeading",
            parent=styles["Heading2"],
            textColor=colors.HexColor("#0f2a44"),
            spaceBefore=10,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Footnote",
            parent=styles["Normal"],
            fontSize=8,
            textColor=colors.HexColor("#555555"),
        )
    )

    def make_table(rows: list[list[str]]) -> Table:
        table = Table(rows, colWidths=[3.5 * inch, 3.7 * inch])
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f2a44")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#d5dce3")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f4f7")]),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        return table

    story = [
        Paragraph("MECHNOVA AI", styles["Brand"]),
        Paragraph("Intelligent Engineering. Faster Innovation.", styles["Tagline"]),
        Paragraph("Shaft Design Report", styles["Heading1"]),
        Paragraph(date.today().strftime("%B %d, %Y"), styles["Normal"]),
        Paragraph("Material", styles["SectionHeading"]),
        Paragraph(escape(material_name), styles["Normal"]),
        Paragraph("Inputs", styles["SectionHeading"]),
        make_table(
            [
                ["Input", "Value"],
                ["Diameter (mm)", f'{inputs["diameter_mm"]}'],
                ["Length (mm)", f'{inputs["length_mm"]}'],
                ["Torque (Nm)", f'{inputs["torque_nm"]}'],
                ["Bending Moment (Nm)", f'{inputs["bending_moment_nm"]}'],
                ["Shear Modulus G (GPa)", f'{inputs["shear_modulus_gpa"]}'],
                ["Allowable Shear Stress (MPa)", f'{inputs["allowable_shear_mpa"]}'],
            ]
        ),
        Paragraph("Results", styles["SectionHeading"]),
        make_table(
            [
                ["Result", "Value"],
                ["Shear Stress (MPa)", f'{results["shear_stress_mpa"]:.2f}'],
                [
                    "Angle of Twist (deg and rad)",
                    f'{results["angle_of_twist_deg"]:.2f} deg / {results["angle_of_twist_rad"]:.4f} rad',
                ],
                ["Bending Stress (MPa)", f'{results["bending_stress_mpa"]:.2f}'],
                ["Polar Moment J (m4)", f'{results["polar_moment_J_m4"]:.2e}'],
                ["Factor of Safety", f'{results["factor_of_safety"]:.2f}'],
            ]
        ),
        Paragraph("Formulas Used", styles["SectionHeading"]),
        Paragraph(
            "tau = 16T/(pi d^3)<br/>"
            "phi = TL/(GJ)<br/>"
            "sigma = 32M/(pi d^3)<br/>"
            "FoS = Allowable / Actual",
            styles["Normal"],
        ),
        Paragraph("Conclusion", styles["SectionHeading"]),
        Paragraph(
            (
                "SAFE"
                if results["factor_of_safety"] >= 1.5
                else "MARGINAL"
                if results["factor_of_safety"] >= 1.0
                else "UNSAFE - redesign required"
            )
            + f' (FoS: {results["factor_of_safety"]:.2f})',
            styles["Normal"],
        ),
        Spacer(1, 12),
        Paragraph(
            "Generated by MECHNOVA AI. Results are based on analytical formulas for "
            "preliminary design only. Verify with standard design data / FEA before "
            "manufacturing.",
            styles["Footnote"],
        ),
    ]

    document.build(story)
    return buffer.getvalue()
