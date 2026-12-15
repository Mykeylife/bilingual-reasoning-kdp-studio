import streamlit as st
from src.generators.quant_engine import generate_number_pyramid
from src.pdf_builder import build_workbook_pdf

st.set_page_config(page_title="Bilingual Reasoning KDP Studio", layout="centered")

st.title("Bilingual Verbal & Quantitative Reasoning Studio")
st.caption("English & French Primary Workbook Generator (Primary 1 – Primary 5)")

grade = st.selectbox("Select Primary Level / Niveau Primaire", [1, 2, 3, 4, 5])
book_mode = st.radio(
    "Book Structure",
    ["Combined Verbal + Quantitative (120 Pages)", "Verbal Reasoning Only", "Quantitative Reasoning Only"]
)
num_units = st.slider("Number of Practice Pages", min_value=10, max_value=115, value=110)

if st.button("Generate Print-Ready KDP PDF", type="primary"):
    units = [generate_number_pyramid(grade) for _ in range(num_units)]
    title = f"Steps to Bilingual Verbal & Quantitative Reasoning - Book {grade}"
    pdf_bytes = build_workbook_pdf(title=title, grade=grade, units=units)

    st.success(f"Generated {num_units + 1} pages for Primary {grade}!")
    st.download_button(
        label="Download KDP Interior PDF",
        data=pdf_bytes,
        file_name=f"Bilingual_Reasoning_Primary_{grade}_120p.pdf",
        mime="application/pdf"
    )
