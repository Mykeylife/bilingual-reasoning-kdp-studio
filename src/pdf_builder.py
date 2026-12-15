from src.shape_renderer import draw_quant_diagram

# Inside the `for idx, unit in enumerate(units, start=1):` loop in build_120_page_workbook:
if unit.get("track") == "quantitative" and "sample_diagram" in unit:
    # Visual Sample Box
    c.setFillColor(colors.HexColor("#FEF9C3"))
    c.rect(MARGIN, PAGE_HEIGHT - 230, PAGE_WIDTH - 2 * MARGIN, 74, fill=1, stroke=1)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(MARGIN + 10, PAGE_HEIGHT - 175, unit["sample_text"])
    draw_quant_diagram(c, MARGIN + 240, PAGE_HEIGHT - 220, unit["sample_diagram"])

    # 2x2 Grid of Vector Diagrams
    positions = [
        (MARGIN, PAGE_HEIGHT - 365),
        (PAGE_WIDTH / 2 + 10, PAGE_HEIGHT - 365),
        (MARGIN, PAGE_HEIGHT - 535),
        (PAGE_WIDTH / 2 + 10, PAGE_HEIGHT - 535),
    ]
    for q, (qx, qy) in zip(unit["questions"], positions):
        c.setFont("Helvetica-Bold", 11)
        c.drawString(qx, qy + 68, f"Question {q['q_num']}")
        draw_quant_diagram(c, qx + 12, qy + 5, q["diagram"])
        c.setFont("Helvetica-Oblique", 9)
        c.setFillColor(colors.HexColor("#475569"))
        c.drawString(qx, qy - 16, f"({q['fr_note']})   Ans: ________")
        c.setFillColor(colors.black)
else:
    # Verbal Reasoning Text Layout
    c.setFillColor(colors.HexColor("#FEF9C3"))
    c.rect(MARGIN, PAGE_HEIGHT - 190, PAGE_WIDTH - 2 * MARGIN, 34, fill=1, stroke=1)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(MARGIN + 10, PAGE_HEIGHT - 177, f"Sample / Exemple :   {unit['sample_text']}")

    y_q = PAGE_HEIGHT - 240
    for q in unit["questions"]:
        c.setFont("Helvetica-Bold", 12)
        c.drawString(MARGIN, y_q, f"{q['q_num']}.   {q['prompt']}")
        c.setFont("Helvetica-Oblique", 9)
        c.setFillColor(colors.HexColor("#475569"))
        c.drawString(MARGIN + 22, y_q - 18, q["fr_note"])
        c.setFillColor(colors.black)
        y_q -= 95
