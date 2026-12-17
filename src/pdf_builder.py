import io
import os
from typing import List, Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader

try:
    from src.shape_renderer import (
        draw_sunlight_watermark,
        draw_verbal_wheel,
        draw_digraph_grid,
        draw_quant_diagram,
    )
except ModuleNotFoundError:
    from shape_renderer import (
        draw_sunlight_watermark,
        draw_verbal_wheel,
        draw_digraph_grid,
        draw_quant_diagram,
    )

PAGE_WIDTH, PAGE_HEIGHT = letter  # 8.5 x 11 inches (612 x 792 pts)
MARGIN = 45
LOGO_PATH = os.path.join("assets", "mykeylife_logo.png")


def _draw_mykeylife_opening_watermark(c: canvas.Canvas) -> None:
    """Draws the custom Mykeylife Education logo watermark on Page 1."""
    if not os.path.exists(LOGO_PATH):
        draw_sunlight_watermark(c, PAGE_WIDTH, PAGE_HEIGHT)
        return

    c.saveState()
    try:
        c.setFillAlpha(0.14)
    except AttributeError:
        pass
    logo_size = 300
    x = (PAGE_WIDTH - logo_size) / 2
    y = (PAGE_HEIGHT - logo_size) / 2 - 45
    c.drawImage(
        ImageReader(LOGO_PATH),
        x,
        y,
        width=logo_size,
        height=logo_size,
        preserveAspectRatio=True,
        mask="auto",
    )
    c.restoreState()


def _draw_page_footer(c: canvas.Canvas, page_num: int, grade: int, subject: str, show_score: bool = True) -> None:
    """Draws the Sunlight footer bar and optional Score box."""
    c.saveState()
    if show_score:
        c.setFillColor(colors.HexColor("#FEF3C7"))
        c.setStrokeColor(colors.HexColor("#D97706"))
        c.setLineWidth(1)
        c.rect(MARGIN, 42, PAGE_WIDTH - 2 * MARGIN, 24, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#92400E"))
        c.setFont("Helvetica-Bold", 10)
        c.drawString(MARGIN + 10, 50, "Score / Note :   _________   /   10")
        c.drawRightString(PAGE_WIDTH - MARGIN - 10, 50, "Date :  ____ / ____ / 20____")

    c.setFillColor(colors.HexColor("#475569"))
    c.setFont("Helvetica", 8.5)
    c.drawCentredString(
        PAGE_WIDTH / 2,
        24,
        f"Page {page_num} of 120 — Sunlight Bilingual Series | Primary {grade} {subject}",
    )
    c.restoreState()


def build_120_page_workbook(title: str, subject: str, grade: int, units: List[Dict[str, Any]]) -> bytes:
    assert len(units) == 106, "Provide exactly 106 units to produce a strict 120-page book."
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    c.setTitle(title)

    # --- PAGE 1: OPENING TITLE PAGE WITH MYKEYLIFE EDUCATION WATERMARK ---
    _draw_mykeylife_opening_watermark(c)

    c.setFillColor(colors.HexColor("#B45309"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 120, "SUNLIGHT BILINGUAL EDUCATIONAL SERIES")

    title_font_size = 20
    while c.stringWidth(title, "Helvetica-Bold", title_font_size) > (PAGE_WIDTH - 2 * MARGIN) and title_font_size > 14:
        title_font_size -= 1

    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", title_font_size)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 165, title)

    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(colors.HexColor("#1E3A8A"))
    c.drawCentredString(
        PAGE_WIDTH / 2,
        PAGE_HEIGHT - 198,
        f"Primary {grade}  |  Primaire {grade} — English & French Edition",
    )

    c.setFillColor(colors.HexColor("#334155"))
    c.setFont("Helvetica-Oblique", 10.5)
    c.drawCentredString(
        PAGE_WIDTH / 2,
        PAGE_HEIGHT - 228,
        "Designed for Francophone & Anglophone Families | Conçu pour les familles francophones et anglophones",
    )

    c.setStrokeColor(colors.HexColor("#F59E0B"))
    c.setLineWidth(1.2)
    c.line(PAGE_WIDTH / 2 - 140, 125, PAGE_WIDTH / 2 + 140, 125)
    c.setFillColor(colors.HexColor("#0F172A"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, 102, "By Michael Akinbode  |  Par Michael Akinbode")
    c.setFillColor(colors.HexColor("#475569"))
    c.setFont("Helvetica", 9.5)
    c.drawCentredString(PAGE_WIDTH / 2, 84, "Mykeylife Education — Bilingual Curriculum & Publishing")
    c.showPage()

    # --- PAGE 2: BILINGUAL TABLE OF CONTENTS (SOMMAIRE) ---
    draw_sunlight_watermark(c, PAGE_WIDTH, PAGE_HEIGHT)
    c.setFillColor(colors.HexColor("#B45309"))
    c.setFont("Helvetica-Bold", 15)
    c.drawString(MARGIN, PAGE_HEIGHT - 58, "Table of Contents  |  Sommaire (Pages 3 – 120)")

    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(MARGIN, PAGE_HEIGHT - 78, "• Guide des Parents / Parent Guide .................... Pages 3 – 4")
    c.drawRightString(PAGE_WIDTH - MARGIN, PAGE_HEIGHT - 78, "• Answer Key / Corrigé ........... Pages 111 – 120")

    c.setStrokeColor(colors.HexColor("#F59E0B"))
    c.setLineWidth(1)
    c.line(MARGIN, PAGE_HEIGHT - 86, PAGE_WIDTH - MARGIN, PAGE_HEIGHT - 86)

    c.setFont("Helvetica", 7.3)
    col_left_x = MARGIN
    col_right_x = PAGE_WIDTH / 2 + 8
    start_y = PAGE_HEIGHT - 102
    row_step = 11.4

    for idx, unit in enumerate(units):
        page_num = idx + 5
        ex_num = idx + 1
        label = f"Ex. {ex_num}: {unit['title_en']} ({unit['title_fr']})"
        if len(label) > 44:
            label = label[:41] + "..."

        if idx < 53:
            x_pos = col_left_x
            y_pos = start_y - idx * row_step
            page_x = PAGE_WIDTH / 2 - 10
        else:
            x_pos = col_right_x
            y_pos = start_y - (idx - 53) * row_step
            page_x = PAGE_WIDTH - MARGIN

        c.drawString(x_pos, y_pos, label)
        c.drawRightString(page_x, y_pos, f"p. {page_num}")

    _draw_page_footer(c, 2, grade, subject, show_score=False)
    c.showPage()

    # --- PAGES 3-4: BILINGUAL PARENT GUIDE (GUIDE DES PARENTS) ---
    for guide_page in (3, 4):
        draw_sunlight_watermark(c, PAGE_WIDTH, PAGE_HEIGHT)
        c.setFillColor(colors.HexColor("#B45309"))
        c.setFont("Helvetica-Bold", 16)
        c.drawString(MARGIN, PAGE_HEIGHT - 70, f"Guide des Parents / Parent Guide (Part {guide_page - 2}/2)")
        c.setFillColor(colors.black)
        c.setFont("Helvetica", 10.5)
        lines = [
            "FR : Ce cahier Sunlight aide les parents francophones à accompagner leurs enfants dans le",
            f"programme anglophone de {subject} (Primary {grade}). Chaque page comporte :",
            "  1. La consigne officielle en anglais (telle qu'elle apparaît aux évaluations).",
            "  2. Sa traduction fidèle en français juste en dessous.",
            "  3. Un encadré 'Astuce parent' expliquant la logique de l'exercice.",
            "  4. Un exemple résolu (Sample / Exemple) avant les exercices d'entraînement.",
            "",
            "EN : How to use this book: Review the worked Sample with your child first,",
            "read the French parent tip if needed, and verify answers in the Corrigé (Pages 111–120).",
        ]
        y = PAGE_HEIGHT - 115
        for line in lines:
            c.drawString(MARGIN, y, line)
            y -= 22
        _draw_page_footer(c, guide_page, grade, subject, show_score=False)
        c.showPage()

    # --- PAGES 5-110: 106 SUNLIGHT EXERCISE UNITS ---
    for idx, unit in enumerate(units, start=1):
        page_num = idx + 4
        draw_sunlight_watermark(c, PAGE_WIDTH, PAGE_HEIGHT)

        c.setFillColor(colors.HexColor("#FEF3C7"))
        c.setStrokeColor(colors.HexColor("#F59E0B"))
        c.setLineWidth(1.2)
        c.rect(MARGIN, PAGE_HEIGHT - 142, PAGE_WIDTH - 2 * MARGIN, 92, fill=1, stroke=1)

        c.setFillColor(colors.HexColor("#92400E"))
        c.setFont("Helvetica-Bold", 11.5)
        header_title = f"Exercise {idx}: {unit['title_en']}  |  Exercice {idx} : {unit['title_fr']}"
        if len(header_title) > 78:
            header_title = header_title[:75] + "..."
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 66, header_title)

        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 86, f"EN: {unit['en_instruction']}")
        c.setFont("Helvetica-Oblique", 9.5)
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 103, f"FR : {unit['fr_instruction']}")

        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(colors.HexColor("#1E3A8A"))
        c.drawString(MARGIN + 10, PAGE_HEIGHT - 124, unit["parent_guide_fr"])
        c.setFillColor(colors.black)

        # --- TRACK A: QUANTITATIVE REASONING LAYOUT ---
        if unit.get("track") == "quantitative":
            if "sample_diagram" in unit:
                c.setFillColor(colors.HexColor("#FFFBEB"))
                c.setStrokeColor(colors.HexColor("#CBD5E1"))
                c.rect(MARGIN, PAGE_HEIGHT - 232, PAGE_WIDTH - 2 * MARGIN, 78, fill=1, stroke=1)
                c.setFillColor(colors.black)
                c.setFont("Helvetica-Bold", 10)
                c.drawString(MARGIN + 12, PAGE_HEIGHT - 176, unit["sample_text"])
                draw_quant_diagram(c, MARGIN + 275, PAGE_HEIGHT - 224, unit["sample_diagram"])

                col_positions = [MARGIN + 5, MARGIN + 180, MARGIN + 355]
                row_positions = [PAGE_HEIGHT - 365, PAGE_HEIGHT - 545]
                grid_coords = [(cx, ry) for ry in row_positions for cx in col_positions]

                for q, (qx, qy) in zip(unit["questions"], grid_coords):
                    c.setFont("Helvetica-Bold", 11)
                    c.drawString(qx, qy + 72, f"{q['q_num']}.")
                    draw_quant_diagram(c, qx + 16, qy + 8, q["diagram"])
                    c.setFont("Helvetica-Oblique", 8.5)
                    c.setFillColor(colors.HexColor("#475569"))
                    c.drawString(qx + 10, qy - 14, q["fr_note"])
                    c.setFillColor(colors.black)
            else:
                c.setFillColor(colors.HexColor("#FFFBEB"))
                    c.drawString(qx + 10, qy - 14, q["fr_note"])
                    c.setFillColor(colors.black)
            else:
                c.setFillColor(colors.HexColor("#FFFBEB"))
                c.setStrokeColor(colors.HexColor("#CBD5E1"))
                c.rect(MARGIN, PAGE_HEIGHT - 190, PAGE_WIDTH - 2 * MARGIN, 36, fill=1, stroke=1)
                c.setFillColor(colors.black)
                c.setFont("Helvetica-Bold", 10.5)
                c.drawString(MARGIN + 12, PAGE_HEIGHT - 176, f"Sample / Exemple :   {unit['sample_text']}")

                y_q = PAGE_HEIGHT - 235
                for q in unit["questions"]:
                    c.setFont("Helvetica-Bold", 11)
                    c.drawString(MARGIN + 8, y_q, f"{q['q_num']}.   {q['prompt']}")
                    c.setFont("Helvetica-Oblique", 8.5)
                    c.setFillColor(colors.HexColor("#475569"))
                    c.drawString(MARGIN + 28, y_q - 16, q["fr_note"])
                    c.setFillColor(colors.black)
                    y_q -= 74

        # --- TRACK B: VERBAL REASONING LAYOUT ---
        else:
            v_mode = unit.get("visual_mode", "text")

            if v_mode in ("word_wheel", "digraph_grid"):
                c.setFillColor(colors.HexColor("#FFFBEB"))
                c.setStrokeColor(colors.HexColor("#CBD5E1"))
                c.rect(MARGIN, PAGE_HEIGHT - 245, PAGE_WIDTH - 2 * MARGIN, 92, fill=1, stroke=1)
                c.setFillColor(colors.black)
                c.setFont("Helvetica-Bold", 10)
                c.drawString(MARGIN + 12, PAGE_HEIGHT - 172, "Sample / Exemple :")

                if v_mode == "word_wheel":
                    sw = unit["sample_wheel"]
                    draw_verbal_wheel(c, MARGIN + 150, PAGE_HEIGHT - 200, sw["center"], sw["outer"])
                    sample_words = sw["words"]
                else:
                    sg = unit["sample_grid"]
                    draw_digraph_grid(c, MARGIN + 108, PAGE_HEIGHT - 234, sg["digraph"], sg["letters"])
                    sample_words = sg["words"]

                c.setFont("Helvetica-Bold", 10)
                for w_idx, word in enumerate(sample_words[:6]):
                    wx = MARGIN + 225 + (w_idx % 3) * 92
                    wy = PAGE_HEIGHT - 190 - (w_idx // 3) * 26
                    c.drawString(wx, wy, word)

                y_q = PAGE_HEIGHT - 310
                for q in unit["questions"]:
                    c.setFont("Helvetica-Bold", 11)
                    c.drawString(MARGIN + 6, y_q + 12, f"{q['q_num']}.")
                    if v_mode == "word_wheel":
                        qw = q["wheel"]
                        draw_verbal_wheel(c, MARGIN + 72, y_q, qw["center"], qw["outer"])
                    else:
                        qg = q["grid"]
                        draw_digraph_grid(c, MARGIN + 32, y_q - 32, qg["digraph"], qg["letters"])

                    c.setFont("Helvetica", 11)
                    for slot in range(6):
                        lx = MARGIN + 145 + (slot % 3) * 122
                        ly = y_q + 14 - (slot // 3) * 32
                        c.drawString(lx, ly, "____________")

                    c.setFont("Helvetica-Oblique", 8.5)
                    c.setFillColor(colors.HexColor("#475569"))
                    c.drawString(MARGIN + 145, y_q - 42, q["fr_note"])
                    c.setFillColor(colors.black)
                    y_q -= 142

            else:
                c.setFillColor(colors.HexColor("#FFFBEB"))
                c.setStrokeColor(colors.HexColor("#CBD5E1"))
                c.rect(MARGIN, PAGE_HEIGHT - 190, PAGE_WIDTH - 2 * MARGIN, 36, fill=1, stroke=1)
                c.setFillColor(colors.black)
                c.setFont("Helvetica-Bold", 10)
                c.drawString(MARGIN + 12, PAGE_HEIGHT - 176, f"Sample / Exemple :   {unit['sample_text']}")

                y_q = PAGE_HEIGHT - 245
                for q in unit["questions"]:
                    c.setFont("Helvetica-Bold", 11)
                    c.drawString(MARGIN + 8, y_q, f"{q['q_num']}.   {q['prompt']}")
                    c.setFont("Helvetica-Oblique", 9)
                    c.setFillColor(colors.HexColor("#475569"))
                    c.drawString(MARGIN + 26, y_q - 18, q["fr_note"])
                    c.setFillColor(colors.black)
                    y_q -= 105

        _draw_page_footer(c, page_num, grade, subject, show_score=True)
        c.showPage()

    # --- PAGES 111-120: 10-PAGE BILINGUAL ANSWER KEY (CORRIGÉ) ---
    units_per_key_page = 11
    for key_idx in range(10):
        page_num = 111 + key_idx
        c.setFillColor(colors.HexColor("#B45309"))
        c.setFont("Helvetica-Bold", 14)
        c.drawString(MARGIN, PAGE_HEIGHT - 60, f"Answer Key / Corrigé — Part {key_idx + 1}/10")
        c.setFillColor(colors.black)

        start_u = key_idx * units_per_key_page
        end_u = min(start_u + units_per_key_page, len(units))

        y_k = PAGE_HEIGHT - 92
        c.setFont("Helvetica", 8.5)
        for u in units[start_u:end_u]:
            ans_line = "  |  ".join([f"Q{q['q_num']}: {q['answer']}" for q in u["questions"]])
            if len(ans_line) > 95:
                mid = len(u["questions"]) // 2 or 1
                part1 = "  |  ".join([f"Q{q['q_num']}: {q['answer']}" for q in u["questions"][:mid]])
                part2 = "  |  ".join([f"Q{q['q_num']}: {q['answer']}" for q in u["questions"][mid:]])
                c.drawString(MARGIN, y_k, f"Ex. {u['unit_number']}:  {part1}")
                c.drawString(MARGIN + 38, y_k - 13, part2)
                y_k -= 56
            else:
                c.drawString(MARGIN, y_k, f"Ex. {u['unit_number']}:  {ans_line}")
                y_k -= 54

        _draw_page_footer(c, page_num, grade, subject, show_score=False)
        c.showPage()

    c.save()
    buffer.seek(0)
    return buffer.read()
