import io
import os
import sys
import tempfile
import zipfile
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

try:
    from src.generators.verbal_engine import generate_verbal_unit
    from src.generators.quant_engine import generate_quant_unit
    from src.pdf_builder import build_120_page_workbook
    from src.build_kdp_cover import build_wraparound_cover
except ModuleNotFoundError:
    from verbal_engine import generate_verbal_unit  # type: ignore[no-redef]
    from quant_engine import generate_quant_unit  # type: ignore[no-redef]
    from pdf_builder import build_120_page_workbook  # type: ignore[no-redef]
    from build_kdp_cover import build_wraparound_cover  # type: ignore[no-redef]


@st.cache_data(show_spinner="Building 120-page print-ready PDF...")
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
        units=units,
    )
    return file_slug, pdf_bytes


def generate_cover_pdf_bytes(back_bytes: bytes, front_bytes: bytes) -> bytes:
    with tempfile.TemporaryDirectory() as tmpdir:
        back_path = os.path.join(tmpdir, "back.png")
        front_path = os.path.join(tmpdir, "front.png")
        out_pdf_path = os.path.join(tmpdir, "kdp_cover.pdf")

        with open(back_path, "wb") as bf:
            bf.write(back_bytes)
        with open(front_path, "wb") as ff:
            ff.write(front_bytes)

        build_wraparound_cover(back_path, front_path, out_pdf_path)

        with open(out_pdf_path, "rb") as pf:
            return pf.read()


st.title("Sunlight Bilingual Reasoning KDP Studio")
st.caption("10 Standalone 120-Page English & French Workbooks (Primary 1 – Primary 5)")

tab_single, tab_batch, tab_cover = st.tabs([
    "Single Book (120 Pages)",
    "Batch Export All 10 Books (ZIP)",
    "KDP Wraparound Cover",
])

with tab_single:
    col1, col2 = st.columns(2)
    with col1:
        subject = st.selectbox(
            "Select Subject / Matière",
            ["Verbal Reasoning", "Quantitative Reasoning"],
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
            mime="application/pdf",
        )

with tab_batch:
    st.write(
        "Generates **10 completely separate 120-page Sunlight PDFs** "
        "(5 Verbal + 5 Quantitative) bundled in one ZIP file:"
    )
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
            mime="application/zip",
        )

with tab_cover:
    st.subheader("Print-Ready KDP Cover Generator (17.5202\" × 11.25\")")
    st.write(
        "Upload your **Front Cover** and **Back Cover** images to stitch them into an "
        "exact 300 DPI Amazon KDP wraparound PDF for a 120-page paperback."
    )

    c_col1, c_col2 = st.columns(2)
    with c_col1:
        cover_subject = st.selectbox(
            "Book Subject",
            ["Verbal_Reasoning", "Quantitative_Reasoning"],
            key="cover_subject",
        )
    with c_col2:
        cover_grade = st.selectbox(
            "Class / Grade",
            list(range(1, 6)),
            key="cover_grade",
        )

    up_col1, up_col2 = st.columns(2)
    with up_col1:
        front_file = st.file_uploader(
            "Upload Front Cover (PNG/JPG)",
            type=["png", "jpg", "jpeg"],
            key="front_cover_up",
        )
    with up_col2:
        back_file = st.file_uploader(
            "Upload Back Cover (PNG/JPG)",
            type=["png", "jpg", "jpeg"],
            key="back_cover_up",
        )

    if front_file is not None and back_file is not None:
        if st.button("Build Print-Ready KDP Cover PDF", type="primary"):
            with st.spinner("Stitching 300 DPI KDP wraparound cover..."):
                cover_pdf_bytes = generate_cover_pdf_bytes(
                    back_file.getvalue(),
                    front_file.getvalue(),
                )
            cover_filename = f"Sunlight_{cover_subject}_Primary_{cover_grade}_KDP_Cover.pdf"
            st.success(f"Generated {cover_filename} (17.5202\" × 11.25\" @ 300 DPI)!")
            st.download_button(
                label=f"Download {cover_filename}",
                data=cover_pdf_bytes,
                file_name=cover_filename,
                mime="application/pdf",
            )
