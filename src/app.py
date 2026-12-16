import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import io
import zipfile
import streamlit as st

try:
    from src.generators.verbal_engine import generate_verbal_unit
    from src.generators.quant_engine import generate_quant_unit
    from src.pdf_builder import build_120_page_workbook
except ModuleNotFoundError:
    from verbal_engine import generate_verbal_unit
    from quant_engine import generate_quant_unit
    from pdf_builder import build_120_page_workbook

st.set_page_config(page_title="Sunlight Bilingual Reasoning KDP Studio", layout="centered")

def create_single_book_pdf(subject: str, grade: int) -> tuple[str, bytes]:
    if subject == "Verbal Reasoning":
        units = [generate_verbal_unit(grade, idx) for idx in range(1, 107)]
        file_slug = f"Sunlight_Bilingual_Verbal_Reasoning_Primary_{grade}_120p.pdf"
        title = f"Sunlight Steps to Bilingual Verbal Reasoning — Book {grade}"
    else:
        units = [generate_quant_unit(grade, idx) for idx in range(1, 107)]
        file_slug = f"Sunlight_Bilingual_Quantitative_Reasoning_Primary_{grade}_120p.pdf"
        title = f"Sunlight Steps to Bilingual Quantitative Reasoning — Book {grade}"

    pdf_bytes = build_120_page_workbook(
        title=title,
        subject=subject,
        grade=grade,
        units=units
    )
    return file_slug, pdf_bytes

st.title("Sunlight Bilingual Reasoning KDP Studio")
st.caption("10 Standalone 120-Page English & French Workbooks (Primary 1 – Primary 5)")

tab_single, tab_batch = st.tabs(["Single Book (120 Pages)", "Batch Export All 10 Books (ZIP)"])

with tab_single:
    col1, col2 = st.columns(2)
    with col1:
        subject = st.selectbox(
            "Select Subject / Matière",
            ["Verbal Reasoning", "Quantitative Reasoning"]
        )
    with col2:
        grade = st.selectbox("Select Class / Classe", [1, 2, 3, 4, 5])

    st.info(f"Target Output: **120-Page Standalone PDF** — Sunlight {subject} (Primary {grade})")

    if st.button(f"Generate 120-Page {subject} PDF", type="primary"):
        file_slug, pdf_bytes = create_single_book_pdf(subject, grade)
        st.success(f"Generated {file_slug} (120 pages exact)!")
        st.download_button(
            label=f"Download {file_slug}",
            data=pdf_bytes,
            file_name=file_slug,
            mime="application/pdf"
        )

with tab_batch:
    st.write("Generates **10 completely separate 120-page Sunlight PDFs** (5 Verbal + 5 Quantitative) bundled in one ZIP file:")
    if st.button("Build All 10 Separate 120-Page PDFs (ZIP)", type="primary"):
        zip_buffer = io.BytesIO()
        progress = st.progress(0)
        total_books = 10
        count = 0

        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
            for g in range(1, 6):
                for subj in ("Verbal Reasoning", "Quantitative Reasoning"):
                    fname, fbytes = create_single_book_pdf(subj, g)
                    zf.writestr(fname, fbytes)
                    count += 1
                    progress.progress(count / total_books)

        zip_buffer.seek(0)
        st.success("All 10 separate 120-page Sunlight PDFs are ready!")
        st.download_button(
            label="Download Sunlight_All_10_Bilingual_Reasoning_Workbooks_120p.zip",
            data=zip_buffer.read(),
            file_name="Sunlight_All_10_Bilingual_Reasoning_Workbooks_120p.zip",
            mime="application/zip"
        )
