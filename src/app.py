import streamlit as st
from src.generators.quant_engine import generate_number_pyramid
from src.pdf_builder import build_workbook_pdf

st.set_page_config(page_title="Bilingual Reasoning KDP Studio", layout="centered")

st.title("Bilingual Reasoning KDP Studio")
st.caption("Dedicated 120-Page English & French Workbooks (Primary 1 – Primary 5)")

col1, col2 = st.columns(2)
with col1:
    subject = st.selectbox(
        "Select Book Subject / Matière",
        ["Verbal Reasoning", "Quantitative Reasoning"]
    )
with col2:
    grade = st.selectbox("Select Class / Classe", [1, 2, 3, 4, 5])

target_pages = 120
st.info(f"Target Output: **120-Page Standalone PDF** — {subject} (Primary {grade})")

if st.button(f"Generate 120-Page {subject} PDF", type="primary"):
    if subject == "Quantitative Reasoning":
        units = [generate_number_pyramid(grade) for _ in range(106)]
        file_slug = f"Bilingual_Quantitative_Reasoning_Primary_{grade}_120p.pdf"
        title = f"Steps to Bilingual Quantitative Reasoning — Book {grade}"
    else:
        # Placeholder until verbal_engine.py is added
        units = [generate_number_pyramid(grade) for _ in range(106)]
        file_slug = f"Bilingual_Verbal_Reasoning_Primary_{grade}_120p.pdf"
        title = f"Steps to Bilingual Verbal Reasoning — Book {grade}"

    pdf_bytes = build_workbook_pdf(title=title, grade=grade, units=units)

    st.success(f"Ready: {file_slug} ({target_pages} pages)")
    st.download_button(
        label=f"Download {file_slug}",
        data=pdf_bytes,
        file_name=file_slug,
        mime="application/pdf"
    )
