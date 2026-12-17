import math
from typing import Dict, Any
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib import colors


def draw_sunlight_watermark(c: Canvas, page_width: float, page_height: float) -> None:
    """Draws a subtle, KDP-print-safe Sunlight emblem watermark in the page center."""
    c.saveState()
    cx, cy = page_width / 2, page_height / 2 - 20
    c.setStrokeColor(colors.HexColor("#E2E8F0"))
    c.setFillColor(colors.HexColor("#F8FAFC"))
    c.setLineWidth(1.5)

    for i in range(16):
        angle = math.radians(i * (360 / 16))
        r_inner = 78 if i % 2 == 0 else 84
        r_outer = 125 if i % 2 == 0 else 108
        x1, y1 = cx + r_inner * math.cos(angle), cy + r_inner * math.sin(angle)
        x2, y2 = cx + r_outer * math.cos(angle), cy + r_outer * math.sin(angle)
        c.line(x1, y1, x2, y2)

    c.circle(cx, cy, 68, fill=1, stroke=1)
    c.setFillColor(colors.white)
    c.circle(cx, cy, 54, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(cx, cy + 4, "SUNLIGHT")
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx, cy - 10, "BILINGUAL SERIES")
    c.restoreState()


def _centered_text(c: Canvas, x: float, y: float, text: str, size: int | float = 11) -> None:
    """Renders centered text, leaving blank spaces instead of '[?]' for student answers."""
    clean_text = str(text).strip()
    if clean_text in ("", "[?]", "?"):
        return
    c.setFont("Helvetica-Bold", size)
    c.drawCentredString(x, y - (size * 0.35), clean_text)


def draw_verbal_wheel(c: Canvas, cx: float, cy: float, center_letter: str, outer_letters: list[str]) -> None:
    """Draws the 8-spoke Letter Wheel for Verbal Reasoning."""
    c.saveState()
    c.setLineWidth(1.2)
    c.setStrokeColor(colors.black)
    r_outer, r_inner = 38, 14

    c.setFillColor(colors.white)
    c.circle(cx, cy, r_outer, fill=1, stroke=1)

    for i in range(8):
        angle = math.radians(i * 45 + 22.5)
        c.line(
            cx + r_inner * math.cos(angle),
            cy + r_inner * math.sin(angle),
            cx + r_outer * math.cos(angle),
            cy + r_outer * math.sin(angle),
        )
        text_angle = math.radians(i * 45)
        tx = cx + 26 * math.cos(text_angle)
        ty = cy + 26 * math.sin(text_angle)
        letter = outer_letters[i] if i < len(outer_letters) else ""
        c.setFillColor(colors.black)
        _centered_text(c, tx, ty, letter, size=10)

    c.setFillColor(colors.HexColor("#FEF9C3"))
    c.circle(cx, cy, r_inner, fill=1, stroke=1)
    c.setFillColor(colors.black)
    _centered_text(c, cx, cy, center_letter, size=11)
    c.restoreState()


def draw_digraph_grid(c: Canvas, x: float, y: float, digraph: str, letters: list[str]) -> None:
    """Draws the 3x3 grid with center digraph circle."""
    c.saveState()
    c.setLineWidth(1.2)
    c.setStrokeColor(colors.black)
    w, h = 84, 66
    c.setFillColor(colors.white)
    c.rect(x, y, w, h, fill=1, stroke=1)

    col_w, row_h = w / 3, h / 3
    for i in range(1, 3):
        c.line(x + i * col_w, y, x + i * col_w, y + h)
        c.line(x, y + i * row_h, x + w, y + i * row_h)

    cell_coords = [
        (0, 2), (1, 2), (2, 2),
        (0, 1),         (2, 1),
        (0, 0), (1, 0), (2, 0),
    ]
    c.setFillColor(colors.black)
    for idx, (col, row) in enumerate(cell_coords):
        if idx < len(letters):
            tx = x + (col + 0.5) * col_w
            ty = y + (row + 0.5) * row_h
            _centered_text(c, tx, ty, letters[idx], size=10)

    cx, cy = x + w / 2, y + h / 2
    c.setFillColor(colors.HexColor("#FEF9C3"))
    c.circle(cx, cy, 13, fill=1, stroke=1)
    c.setFillColor(colors.black)
    _centered_text(c, cx, cy, digraph, size=10)
    c.restoreState()


def _draw_polygon(c: Canvas, cx: float, cy: float, radius: float, sides: int, rotation_deg: float = 90) -> None:
    path = c.beginPath()
    for i in range(sides):
        angle = math.radians(rotation_deg + i * (360 / sides))
        px = cx + radius * math.cos(angle)
        py = cy + radius * math.sin(angle)
        if i == 0:
            path.moveTo(px, py)
        else:
            path.lineTo(px, py)
    path.close()
    c.drawPath(path, fill=1, stroke=1)


def draw_quant_diagram(c: Canvas, x: float, y: float, diagram: Dict[str, Any]) -> None:
    """Draws Quantitative Reasoning vector puzzles, shapes, fractions, multiplication, and division."""
    c.saveState()
    c.setLineWidth(1.3)
    c.setStrokeColor(colors.black)
    dtype = diagram["shape_type"]

    if dtype == "triangle":
        p1 = (x + 55, y + 48)
        p2 = (x + 22, y + 8)
        p3 = (x + 88, y + 8)
        c.line(*p1, *p2)
        c.line(*p2, *p3)
        c.line(*p3, *p1)
        c.setFillColor(colors.black)
        _centered_text(c, x + 55, y + 58, diagram["top"], size=10)
        _centered_text(c, x + 8, y + 8, diagram["left"], size=10)
        _centered_text(c, x + 104, y + 8, diagram["right"], size=10)

    elif dtype == "pedestal":
        c.setFillColor(colors.white)
        c.rect(x + 36, y, 36, 48, fill=1, stroke=1)
        c.rect(x, y, 36, 22, fill=1, stroke=1)
        c.rect(x + 72, y, 36, 22, fill=1, stroke=1)
        c.setFillColor(colors.black)
        _centered_text(c, x + 54, y + 34, diagram["top"], size=10)
        _centered_text(c, x + 18, y + 11, diagram["left"], size=10)
        _centered_text(c, x + 90, y + 11, diagram["right"], size=10)

    elif dtype == "domino_circle":
        c.setFillColor(colors.white)
        c.rect(x + 14, y + 32, 40, 22, fill=1, stroke=1)
        c.rect(x + 54, y + 32, 40, 22, fill=1, stroke=1)
        c.circle(x + 54, y + 12, 13, fill=1, stroke=1)
        c.setFillColor(colors.black)
        _centered_text(c, x + 34, y + 43, diagram["left"], size=10)
        _centered_text(c, x + 74, y + 43, diagram["right"], size=10)
        _centered_text(c, x + 54, y + 12, diagram["bottom"], size=10)

    elif dtype == "pyramid":
        box_w, box_h = 46, 22
        c.setFillColor(colors.HexColor("#FEF9C3"))
        c.rect(x + box_w / 2 + 8, y + box_h + 6, box_w, box_h, fill=1, stroke=1)
        c.setFillColor(colors.white)
        c.rect(x + 8, y + 6, box_w, box_h, fill=1, stroke=1)
        c.rect(x + box_w + 8, y + 6, box_w, box_h, fill=1, stroke=1)
        c.setFillColor(colors.black)
        _centered_text(c, x + box_w + 8, y + box_h * 1.5 + 6, diagram["top"], size=10)
        _centered_text(c, x + box_w * 0.5 + 8, y + box_h * 0.5 + 6, diagram["left"], size=10)
        _centered_text(c, x + box_w * 1.5 + 8, y + box_h * 0.5 + 6, diagram["right"], size=10)

    elif dtype == "wing_box":
        cy = y + 30
        left_cx, mid_x, right_cx = x + 16, x + 38, x + 94
        c.line(left_cx + 13, cy, mid_x, cy)
        c.line(mid_x + 34, cy, right_cx - 13, cy)
        c.setFillColor(colors.white)
        c.circle(left_cx, cy, 13, fill=1, stroke=1)
        c.circle(right_cx, cy, 13, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#F1F5F9"))
        c.rect(mid_x, cy - 14, 34, 28, fill=1, stroke=1)
        c.setFillColor(colors.black)
        _centered_text(c, left_cx, cy, diagram["left"], size=9.5)
        _centered_text(c, mid_x + 17, cy, diagram["center"], size=9.5)
        _centered_text(c, right_cx, cy, diagram["right"], size=9.5)

    elif dtype == "shape_id":
        shape_name = diagram.get("shape_name", "circle")
        cx, cy = x + 54, y + 36
        c.setFillColor(colors.HexColor("#FEF9C3"))
        if shape_name == "circle":
            c.circle(cx, cy, 22, fill=1, stroke=1)
        elif shape_name == "square":
            c.rect(cx - 20, cy - 20, 40, 40, fill=1, stroke=1)
        elif shape_name == "rectangle":
            c.rect(cx - 28, cy - 15, 56, 30, fill=1, stroke=1)
        elif shape_name == "triangle":
            _draw_polygon(c, cx, cy - 3, 24, 3, 90)
        elif shape_name == "pentagon":
            _draw_polygon(c, cx, cy, 22, 5, 90)
        elif shape_name == "hexagon":
            _draw_polygon(c, cx, cy, 22, 6, 30)
        elif shape_name == "cube":
            c.rect(cx - 18, cy - 18, 28, 28, fill=1, stroke=1)
            c.line(cx - 18, cy + 10, cx - 8, cy + 20)
            c.line(cx + 10, cy + 10, cx + 20, cy + 20)
            c.line(cx + 10, cy - 18, cx + 20, cy - 8)
            c.line(cx - 8, cy + 20, cx + 20, cy + 20)
            c.line(cx + 20, cy + 20, cx + 20, cy - 8)
        elif shape_name == "cylinder":
            c.rect(cx - 16, cy - 16, 32, 32, fill=1, stroke=1)
            c.ellipse(cx - 16, cy + 10, cx + 16, cy + 22, fill=1, stroke=1)
            c.ellipse(cx - 16, cy - 22, cx + 16, cy - 10, fill=0, stroke=1)
        c.setFillColor(colors.black)
        _centered_text(c, cx, y + 4, diagram.get("label", ""), size=9)

    elif dtype == "fraction_bar":
        total_parts = max(2, int(diagram.get("denominator", 4)))
        shaded_parts = max(0, min(total_parts, int(diagram.get("numerator", 1))))
        bar_w, bar_h = 96, 24
        part_w = bar_w / total_parts
        start_x, start_y = x + 6, y + 26
        for i in range(total_parts):
            c.setFillColor(colors.HexColor("#F59E0B") if i < shaded_parts else colors.white)
            c.rect(start_x + i * part_w, start_y, part_w, bar_h, fill=1, stroke=1)
        c.setFillColor(colors.black)
        _centered_text(c, x + 54, y + 10, diagram.get("label", ""), size=10)

    elif dtype == "mult_box":
        c.setFillColor(colors.HexColor("#FEF9C3"))
        c.circle(x + 22, y + 32, 15, fill=1, stroke=1)
        c.setFillColor(colors.white)
        c.circle(x + 54, y + 32, 15, fill=1, stroke=1)
        c.rect(x + 76, y + 18, 30, 28, fill=1, stroke=1)
        c.setFillColor(colors.black)
        _centered_text(c, x + 22, y + 32, diagram.get("left", ""), size=9.5)
        _centered_text(c, x + 54, y + 32, diagram.get("mid", ""), size=9.5)
        _centered_text(c, x + 91, y + 32, diagram.get("right", ""), size=9.5)

    c.restoreState()
