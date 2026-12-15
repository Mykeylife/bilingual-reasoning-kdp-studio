import io
from typing import List, Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

PAGE_WIDTH, PAGE_HEIGHT = letter  # 8.5 x 11 inches (612 x 792 pts)
MARGIN = 45

def build_workbook_pdf(title: str, grade: int, units: List[Dict[str, Any]]) -> bytes:
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    c.setTitle(title)

    # 1. Title Page
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 180, title)
    c.setFont("Helvetica", 14)
    c.drawCentredString(
        PAGE_WIDTH / 2,
        PAGE_HEIGHT - 215,
        f"Primary {grade} | Primaire {grade} — Bilingual English & French Edition"
    )
    c.showPage()

    # 2. Unit Pages (Paired English Exercise + French Parent Guide)
    for idx, unit in enumerate(units, start=1):
        # Header Bar
        c.setFillColor(colors.HexColor("#F0F4F8"))
        c.rect(MARGIN, PAGE_HEIGHT - 125, PAGE_WIDTH - 2 * MARGIN, 75, fill=1, stroke=1)

        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 70, f"Unit {idx}: {unit['en_instruction']}")
        c.setFont("Helvetica-Oblique", 10)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 90, f"Unité {idx} : {unit['fr_instruction']}")
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(colors.HexColor("#1E3A8A"))
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 110, unit["parent_guide_fr"])

        # Sample Box
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 11)
        s = unit["sample"]
        c.drawString(MARGIN, PAGE_HEIGHT - 160, f"Sample / Exemple :  [ {s['left']} ] + [ {s['right']} ] = [ {s['top']} ]")

        # Puzzle Box
        p = unit["puzzle"]
        c.setFont("Helvetica", 13)
        c.drawString(MARGIN, PAGE_HEIGHT - 210, f"Solve / Résoudre :   [ {p['left']} ] + [ {p['right']} ] = [ {p['top']} ]")

        # Footer Page Number
        c.setFont("Helvetica", 9)
        c.drawCentredString(PAGE_WIDTH / 2, 28, f"Page {idx + 1} — Bilingual Verbal & Quantitative Reasoning")
        c.showPage()

    c.save()
    buffer.seek(0)
    return buffer.read()
