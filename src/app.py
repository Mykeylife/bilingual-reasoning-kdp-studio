import streamlit as st
from src.generators.verbal_engine import generate_verbal_unit
from src.generators.quant_engine import generate_quant_unit
from src.pdf_builder import build_120_page_workbook

st.set_page_config(page_title="Bilingual Reasoning KDP Studio", layout="centered")

st.title("Bilingual Reasoning KDP Studio")
st.caption("Standalone 120-Page English & French Workbooks (Primary 1 – Primary 5)")

col1, col2 = st.columns(2)
with col1:
    subject = st.selectbox(
        "Select Book Subject / Matière",
        ["Verbal Reasoning", "Quantitative Reasoning"]
    )
with col2:
    grade = st.selectbox("Select Class / Classe", [1, 2, 3, 4, 5])

st.info(f"Target Output: **120-Page Standalone PDF** — {subject} (Primary {grade})")

if st.button(f"Generate 120-Page {subject} PDF", type="primary"):
    if subject == "Verbal Reasoning":
        units = [generate_verbal_unit(grade, idx) for idx in range(1, 107)]
        file_slug = f"Bilingual_Verbal_Reasoning_Primary_{grade}_120p.pdf"
        title = f"Steps to Bilingual Verbal Reasoning — Book {grade}"
    else:
        units = [generate_quant_unit(grade, idx) for idx in range(1, 107)]
        file_slug = f"Bilingual_Quantitative_Reasoning_Primary_{grade}_120p.pdf"
        title = f"Steps to Bilingual Quantitative Reasoning — Book {grade}"

    pdf_bytes = build_120_page_workbook(
        title=title,
        subject=subject,
        grade=grade,
        units=units
    )

    st.success(f"Generated {file_slug} (120 pages exact)!")
    st.download_button(
        label=f"Download {file_slug}",
        data=pdf_bytes,
        file_name=file_slug,
        mime="application/pdf"
    )
