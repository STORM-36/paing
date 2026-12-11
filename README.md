# Bangladesh Export and Import Trends

**A Python project for Application of Python in Business (0613-201)**

Monthly and annual analysis of selected Bangladesh export and import categories,
with a CSV dataset, Python analysis, charts, an academic report draft, and an
interactive Streamlit dashboard.

## Academic details

| Field | Details |
|---|---|
| Student | Thay Thay Wong |
| Program | BBA in Accounting |
| Department | Accounting |
| Institution | Daffodil International University |
| Semester | 5th semester |
| Course | Application of Python in Business |
| Course code | 0613-201 |
| Course teacher | S.K.M Shadekul Islam |
| Project topic | 56 — Export and Import Trends in Bangladesh |

This is student coursework. Institution and teacher names identify the academic
context; they do not imply institutional endorsement.

## Research question and scope

How did the monthly values and annual totals of selected export and import
product categories change between FY2024-25 and FY2025-26?

The working dataset contains **288 observations**: 12 selected categories ×
12 months × two fiscal years. Months follow July–June order. Values are in
**million Bangladeshi Taka (BDT)**.

- Exports: knitted garments, non-knitted garments, raw hides/skins/leather,
  and shrimps/prawn.
- Imports: machinery/parts, electrical machinery, soya bean, palm oil, rice,
  wheat, iron/steel, and plastics/articles.

Source recorded in the dataset: [BBS Foreign Trade Statistics, June 2026,
Tables 5–11](https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2026/8/e3463caf-4c49-4455-b15b-f7b3d1301e60.pdf).
See the [data dictionary](DATA_DICTIONARY.md) for field definitions.

Selected categories do not represent all Bangladesh trade. Values are nominal.
This analysis describes patterns without establishing causes or forecasting
future trade. Before submission, reconcile transcribed values and reporting
status with the source tables.

## Chart previews

![Annual category comparisons](bangladesh_trade_category_trends.png)

![Monthly category trends](bangladesh_trade_category_monthly_trends.png)

## Run the dashboard

The dashboard includes trade-flow, fiscal-year, and product filters; summary
metrics; annual and monthly charts; monthly animation; filtered CSV downloads;
and methods and limitations.

From this repository folder, with Python installed:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Reproduce the analysis

```sh
python build_trade_category_dataset.py
python analyze_trade_categories.py
python test_app_smoke.py
```

The builder reconstructs the CSV from transcribed values stored in the script;
it does not download updated statistics. The analysis recalculates annual
totals, year-on-year changes, and both figures.

```text
BBS source tables → transcribed values → monthly CSV
                                           ├─ Python → summary and charts
                                           ├─ Streamlit → interactive dashboard
                                           └─ report → methods and findings
```

## Academic report

- [Editable Word draft](report/bangladesh_trade_ieee_draft.docx)
- [PDF draft](report/bangladesh_trade_ieee_draft.pdf)
- [Report text](report_draft.md)
- [Submission checklist](SUBMISSION_CHECKLIST.md)

Both generators share the academic details in `report_identity.py`.

```sh
python build_ieee_report.py
python build_ieee_pdf.py
```

The PDF is generated separately from the DOCX. The Word document still needs
a visual check and PDF export to confirm the supplied template's layout.
These are drafts, not a published paper.

On Windows, `./run_project.ps1` runs the complete build and smoke test after
installing the requirements.

## Deploy on Streamlit Community Cloud

The source is on GitHub; the live dashboard is not yet deployed.
Sign in at [Streamlit Community Cloud](https://share.streamlit.io/), connect
GitHub, and deploy using:

| Setting | Value |
|---|---|
| Repository | `STORM-36/paing` |
| Branch | `main` |
| Main file path | `app.py` |

Keep `app.py`, `requirements.txt`, and the category CSV at the repository root.
The dashboard theme is in `.streamlit/config.toml`.
