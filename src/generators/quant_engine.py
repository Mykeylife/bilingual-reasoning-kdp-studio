from typing import Dict, Any
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib import colors

def draw_centered_text(c: Canvas, x: float, y: float, text: str, font_size: int = 12) -> None:
    c.setFont("Helvetica-Bold", font_size)
    c.drawCentredString(x, y - (font_size * 0.35), text)

def draw_quant_diagram(c: Canvas, x: float, y: float, diagram: Dict[str, Any]) -> None:
    """Draws vector shapes for Quantitative Reasoning at anchor (x, y)."""
    c.saveState()
    c.setLineWidth(1.4)
    c.setStrokeColor(colors.black)
    dtype = diagram["shape_type"]

    if dtype == "pyramid":
        # Top brick centered above two bottom bricks
        box_w, box_h = 54, 26
        # Top box
        c.setFillColor(colors.HexColor("#F8FAFC"))
        c.rect(x + box_w / 2, y + box_h, box_w, box_h, fill=1, stroke=1)
        # Bottom-left box
        c.setFillColor(colors.white)
        c.rect(x, y, box_w, box_h, fill=1, stroke=1)
        # Bottom-right box
        c.rect(x + box_w, y, box_w, box_h, fill=1, stroke=1)

        c.setFillColor(colors.black)
        draw_centered_text(c, x + box_w, y + box_h * 1.5, diagram["top"])
        draw_centered_text(c, x + box_w * 0.5, y + box_h * 0.5, diagram["left"])
        draw_centered_text(c, x + box_w * 1.5, y + box_h * 0.5, diagram["right"])

    elif dtype == "winged_box":
        # Left circle -- horizontal connector -- Center square -- connector -- Right circle
        cy = y + 18
        left_cx, mid_x, right_cx = x + 22, x + 85, x + 178
        c.line(left_cx + 18, cy, mid_x, cy)
        c.line(mid_x + 44, cy, right_cx - 18, cy)

        c.setFillColor(colors.white)
        c.circle(left_cx, cy, 18, fill=1, stroke=1)
        c.circle(right_cx, cy, 18, fill=1, stroke=1)

        c.setFillColor(colors.HexColor("#F1F5F9"))
        c.rect(mid_x, cy - 18, 44, 36, fill=1, stroke=1)

        c.setFillColor(colors.black)
        draw_centered_text(c, left_cx, cy, diagram["left"])
        draw_centered_text(c, mid_x + 22, cy, diagram["center"])
        draw_centered_text(c, right_cx, cy, diagram["right"])

    elif dtype == "chain":
        # 4 connected rounded boxes with directional arrows
        cy = y + 16
        step_x = 68
        for idx, val in enumerate(diagram["values"]):
            bx = x + idx * step_x
            c.setFillColor(colors.HexColor("#FEFCE8") if val == "?" else colors.white)
            c.roundRect(bx, cy - 15, 44, 30, 5, fill=1, stroke=1)
            c.setFillColor(colors.black)
            draw_centered_text(c, bx + 22, cy, val)

            if idx < 3:
                ax1 = bx + 46
                ax2 = bx + step_x - 2
                c.line(ax1, cy, ax2, cy)
                c.line(ax2 - 5, cy + 4, ax2, cy)
                c.line(ax2 - 5, cy - 4, ax2, cy)

    c.restoreState()
