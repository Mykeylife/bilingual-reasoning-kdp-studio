import os
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

# Exact KDP specs for 120-page, 8.5" x 11", Black & White (White Paper)
TRIM_W = 8.5
TRIM_H = 11.0
BLEED = 0.125
SPINE_W = 120 * 0.002252  # 0.27024 inches

TOTAL_W_IN = (TRIM_W * 2) + SPINE_W + (BLEED * 2)  # 17.52024 in
TOTAL_H_IN = TRIM_H + (BLEED * 2)                  # 11.25 in

DPI = 300
TOTAL_W_PX = round(TOTAL_W_IN * DPI)         # 5256 px
TOTAL_H_PX = round(TOTAL_H_IN * DPI)         # 3375 px
PANEL_W_PX = round((TRIM_W + BLEED) * DPI)   # 2588 px


def build_wraparound_cover(
    back_img_path: str,
    front_img_path: str,
    output_pdf_path: str,
) -> None:
    back_img = Image.open(back_img_path).convert("RGB")
    front_img = Image.open(front_img_path).convert("RGB")

    # Resize front and back covers to exact trim + outer bleed dimensions
    back_resized = back_img.resize((PANEL_W_PX, TOTAL_H_PX), Image.Resampling.LANCZOS)
    front_resized = front_img.resize((PANEL_W_PX, TOTAL_H_PX), Image.Resampling.LANCZOS)

    # Create full wraparound canvas
    full_cover = Image.new("RGB", (TOTAL_W_PX, TOTAL_H_PX))

    # Paste Back Cover on left, Front Cover on right
    full_cover.paste(back_resized, (0, 0))
    front_x = TOTAL_W_PX - PANEL_W_PX
    full_cover.paste(front_resized, (front_x, 0))

    # Fill the center spine seamlessly by blending inner edges
    spine_start_x = PANEL_W_PX
    spine_end_x = front_x
    for y in range(TOTAL_H_PX):
        left_px = back_resized.getpixel((PANEL_W_PX - 1, y))
        right_px = front_resized.getpixel((0, y))
        if isinstance(left_px, tuple) and isinstance(right_px, tuple):
            mid_rgb = (
                (left_px[0] + right_px[0]) // 2,
                (left_px[1] + right_px[1]) // 2,
                (left_px[2] + right_px[2]) // 2,
            )
            for x in range(spine_start_x, spine_end_x):
                full_cover.putpixel((x, y), mid_rgb)

    # Save temporary high-res PNG and wrap into exact KDP-sized PDF
    temp_png = output_pdf_path.replace(".pdf", "_temp.png")
    full_cover.save(temp_png, dpi=(DPI, DPI))

    c = canvas.Canvas(output_pdf_path, pagesize=(TOTAL_W_IN * inch, TOTAL_H_IN * inch))
    c.drawImage(temp_png, 0, 0, width=TOTAL_W_IN * inch, height=TOTAL_H_IN * inch)
    c.showPage()
    c.save()

    if os.path.exists(temp_png):
        os.remove(temp_png)
    print(f"Saved print-ready KDP cover: {output_pdf_path}")


if __name__ == "__main__":
    os.makedirs("covers", exist_ok=True)
    # Example usage:
    # build_wraparound_cover(
    #     "covers/verbal_p1_back.png",
    #     "covers/verbal_p1_front.png",
    #     "covers/Verbal_Reasoning_P1_KDP_Cover.pdf",
    # )
