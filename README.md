# bilingual-reasoning-kdp-studio
bilingual-reasoning-kdp-studio/
├── app.py                      # Streamlit web dashboard (UI & live PDF preview/download)
├── requirements.txt            # Dependencies (streamlit, reportlab, pydantic)
├── README.md                   # Project documentation
├── data/                       # Bilingual JSON curriculum datasets (Primary 1 to 5)
│   ├── primary_1.json
│   ├── primary_2.json
│   ├── primary_3.json
│   ├── primary_4.json
│   └── primary_5.json
├── src/
│   ├── __init__.py
│   ├── models.py               # Data validation schemas (Exercise, Unit, GradeBook)
│   ├── generators/             # Procedural puzzle & math engines (infinite variations)
│   │   ├── __init__.py
│   │   ├── verbal_engine.py    # Analogies, synonyms/antonyms, anagrams, word patterns
│   │   └── quant_engine.py     # Number patterns, shape math, coding/decoding
│   └── pdf_builder.py          # ReportLab 8.5" x 11" KDP print-ready PDF generator
└── output/                     # Local folder for generated PDFs (add to .gitignore)
