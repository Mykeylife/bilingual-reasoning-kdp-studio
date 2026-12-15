import io
from typing import List, Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

PAGE_WIDTH, PAGE_HEIGHT = letter  # 8.5 x 11 inches
MARGIN = 45

def build_120_page_workbook(title: str, subject: str, grade: int, units: List[Dict[str, Any]]) -> bytes:
    assert len(units) == 106, "Provide exactly 106 units to produce a strict 120-page book."
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    c.setTitle(title)

    # --- PAGE 1: TITLE PAGE ---
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 180, title)
    c.setFont("Helvetica", 14)
    c.drawCentredString(
        PAGE_WIDTH / 2,
        PAGE_HEIGHT - 215,
        f"Primary {grade} | Primaire {grade} — Bilingual English & French Edition"
    )
    c.setFont("Helvetica-Oblique", 11)
    c.drawCentredString(
        PAGE_WIDTH / 2,
        PAGE_HEIGHT - 245,
        "Designed for Francophone & Anglophone Families | Conçu pour les familles francophones et anglophones"
    )
    c.showPage()

    # --- PAGE 2: COPYRIGHT & EDITION INFO ---
    c.setFont("Helvetica-Bold", 12)
    c.drawString(MARGIN, PAGE_HEIGHT - 100, f"{title} — Primary {grade}")
    c.setFont("Helvetica", 10)
    c.drawString(MARGIN, PAGE_HEIGHT - 125, "All rights reserved. Print-ready 8.5 x 11 in KDP Interior Edition.")
    c.drawString(MARGIN, PAGE_HEIGHT - 145, "Tous droits réservés. Édition bilingue anglais-français.")
    c.showPage()

    # --- PAGES 3-4: BILINGUAL PARENT GUIDE (GUIDE DES PARENTS) ---
    for guide_page in (3, 4):
        c.setFont("Helvetica-Bold", 16)
        c.drawString(MARGIN, PAGE_HEIGHT - 70, f"Guide des Parents / Parent Guide (Part {guide_page - 2}/2)")
        c.setFont("Helvetica", 11)
        lines = [
            "FR : Ce cahier aide les parents francophones à accompagner leurs enfants dans le",
            f"programme anglophone de {subject} (Primary {grade}). Chaque page comporte :",
            "  1. La consigne officielle en anglais (telle qu'elle apparaît aux examens).",
            "  2. Sa traduction fidèle en français juste en dessous.",
            "  3. Un encadré 'Astuce parent' expliquant la logique de l'exercice.",
            "  4. Un exemple résolu (Sample) avant les 4 questions d'entraînement.",
            "",
            "EN : How to use this book: Review the worked Sample with your child first,",
            "read the French parent tip if needed, and verify answers in the Corrigé (Pages 111–120)."
        ]
        y = PAGE_HEIGHT - 115
        for line in lines:
            c.drawString(MARGIN, y, line)
            y -= 22
        c.setFont("Helvetica", 9)
        c.drawCentredString(PAGE_WIDTH / 2, 28, f"Page {guide_page}")
        c.showPage()

    # --- PAGES 5-110: 106 EXERCISE UNITS ---
    for idx, unit in enumerate(units, start=1):
        page_num = idx + 4
        # Top Bilingual Header Box
        c.setFillColor(colors.HexColor("#F1F5F9"))
        c.rect(MARGIN, PAGE_HEIGHT - 145, PAGE_WIDTH - 2 * MARGIN, 95, fill=1, stroke=1)

        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 68, f"Unit {idx}: {unit['title_en']}  |  Unité {idx} : {unit['title_fr']}")

        c.setFont("Helvetica", 10)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 88, f"EN: {unit['en_instruction']}")
        c.setFont("Helvetica-Oblique", 10)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 105, f"FR : {unit['fr_instruction']}")

        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(colors.HexColor("#1E3A8A"))
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 126, unit["parent_guide_fr"])

        # Worked Sample Box
        c.setFillColor(colors.HexColor("#FEF9C3"))
        c.rect(MARGIN, PAGE_HEIGHT - 190, PAGE_WIDTH - 2 * MARGIN, 34, fill=1, stroke=1)
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 177, f"Sample / Exemple :   {unit['sample_text']}")

        # 4 Practice Questions
        y_q = PAGE_HEIGHT - 240
        for q in unit["questions"]:
            c.setFont("Helvetica-Bold", 12)
            c.drawString(MARGIN, y_q, f"{q['q_num']}.   {q['prompt']}")
            c.setFont("Helvetica-Oblique", 9)
            c.setFillColor(colors.HexColor("#475569"))
            c.drawString(MARGIN + 22, y_q - 18, q["fr_note"])
            c.setFillColor(colors.black)
            y_q -= 95

        c.setFont("Helvetica", 9)
        c.drawCentredString(PAGE_WIDTH / 2, 28, f"Page {page_num} of 120 — Primary {grade} {subject}")
        c.showPage()

    # --- PAGES 111-120: 10-PAGE BILINGUAL ANSWER KEY (CORRIGÉ) ---
    units_per_key_page = 11
    for key_idx in range(10):
        page_num = 111 + key_idx
        c.setFont("Helvetica-Bold", 14)
        c.drawString(MARGIN, PAGE_HEIGHT - 60, f"Answer Key / Corrigé — Part {key_idx + 1}/10")
        start_u = key_idx * units_per_key_page
        end_u = min(start_u + units_per_key_page, len(units))

        y_k = PAGE_HEIGHT - 95
        c.setFont("Helvetica", 9.5)
        for u in units[start_u:end_u]:
            ans_line = "   |   ".join([f"Q{q['q_num']}: {q['answer']}" for q in u["questions"]])
            c.drawString(MARGIN, y_k, f"Unit {u['unit_number']}:   {ans_line}")
            y_k -= 56

        c.setFont("Helvetica", 9)
        c.drawCentredString(PAGE_WIDTH / 2, 28, f"Page {page_num} of 120 — Answer Key / Corrigé")
        c.showPage()

    c.save()
    buffer.seek(0)
    return buffer.read()
