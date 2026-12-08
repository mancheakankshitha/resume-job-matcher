# AI Resume–Job Matching & Skill Gap Analyzer

A Streamlit web app that reads a candidate's resume, compares it with a job description, and shows **which required skills the resume already covers, which are missing, and an overall match score**.

## How it works

1. **Resume parsing:** upload a PDF or DOCX resume; the text is extracted with `pypdf` and `python-docx`.
2. **Text cleaning:** lower-casing, whitespace and special-character cleanup (keeps tokens like `c++`, `c#`, `.net`).
3. **Skill extraction:** the cleaned resume and job description are matched against a database of **8,753 technologies** (from `software_skills.csv`, an O*NET-SOC technology skills dataset with 31,821 rows and 923 occupations) using whole-word pattern matching.
4. **Skill gap analysis:** the skills required by the job are compared with the skills found in the resume to get matched skills, missing skills and a match percentage.
5. **Dashboard:** a match-score ring, summary cards and tag lists of matched and missing skills to learn.

**Match score** = matched job skills ÷ all skills found in the job description × 100.

## Features

- PDF and DOCX resume upload
- Paste any job description
- Match score with a result message (strong / good / partial / low fit)
- Matched skills and missing skills ("topics to learn")
- Responsive, custom-styled Streamlit interface

## Tech stack

Python, Streamlit, Pandas, Scikit-learn, pypdf, python-docx, regular expressions, HTML/CSS.

## Project structure

```
resume-job-matcher/
├── app.py               # Streamlit interface and results dashboard
├── resume_parser.py     # PDF / DOCX text extraction
├── text_processor.py    # text cleaning and tokenizing
├── skill_extractor.py   # skill database loading and skill extraction
├── skill_gap.py         # matched / missing skills and match percentage
├── matcher.py           # TF-IDF cosine-similarity helper (experimental, not used by the dashboard)
├── software_skills.csv  # technology skills database
└── requirements.txt
```

## Run locally

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open the link shown in the terminal (usually http://localhost:8501), upload a resume, paste a job description and click **Analyze**.

## Limitations

- Skill extraction is dictionary-based: it finds only technologies present in the database and does not understand context or synonyms (for example "ML" vs "machine learning").
- The match score measures skill overlap, not overall candidate quality.
- Scanned (image-only) PDFs cannot be read, because there is no OCR step.

## Possible improvements

- Add semantic matching with sentence embeddings
- Add synonym handling and a larger modern skills list
- Add OCR for scanned resumes
