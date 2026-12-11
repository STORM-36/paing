# Bangladesh Export and Import Trends Project Roadmap

## Project objective

Study how selected Bangladesh export and import product categories changed by
month and fiscal year, then communicate the findings in an IEEE research paper
and an optional interactive Streamlit showcase.

## Frozen research scope

- Topic: 56, Export and Import Trends in Bangladesh.
- Title: Monthly and Annual Export and Import Trends in Bangladesh: A
  Category-Level Analysis of FY2024-25 and FY2025-26.
- Research question: How did the monthly values and annual totals of selected
  export and import product categories in Bangladesh change between FY2024-25
  and FY2025-26?
- Data: 12 product categories, July-June fiscal-year order, 288 observations.
- Unit: million BDT (million Taka).
- Source: Bangladesh Bureau of Statistics Foreign Trade Statistics, June 2026,
  Tables 5-11.
- Analysis type: descriptive secondary-data analysis. The project does not
  claim causation or forecast future trade.

## Two deliverable tracks

### Track A: assessed academic submission

1. Clean CSV dataset.
2. Reproducible Python script or notebook.
3. Annual summary table and monthly/annual charts.
4. IEEE conference-template report exported as PDF.
5. Dataset file or exact source link with retrieval instructions.

Current working outputs are in the `report/` folder. The PDF and DOCX are
drafts until the author, department, and institution placeholders are replaced
and the final file is checked against the supplied template in Word or
LibreOffice.

### Track B: optional public showcase

1. GitHub repository containing the code, data, README, requirements, charts,
   and report PDF.
2. Streamlit application that reads the same CSV and presents filters, KPIs,
   interactive charts, data preview, source notes, and limitations.
3. Public Streamlit Community Cloud URL linked from the README and report only
   as an optional project resource.

The showcase must reuse the verified dataset and calculations from Track A. It
must not introduce a second dataset or different definitions.

## Data flow

```text
BBS source tables
      |
      v
build_trade_category_dataset.py
      |
      v
category monthly CSV
      |
      +--> analyze_trade_categories.py
      |        |
      |        +--> annual summary CSV
      |        +--> annual comparison chart
      |        +--> monthly small-multiple chart
      |
      +--> app.py (optional Streamlit showcase)
      |
      v
IEEE paper: methods, results, discussion, limitations, references
```

## Build stages

### Stage 0: scope and evidence

- Keep the title, question, period, categories, unit, and source fixed.
- Record the number of observations and the limitations.
- Do not add physical survey data or unrelated indicators.

### Stage 1: data layer

- Keep the CSV in long format.
- Required fields: fiscal year, month number, month, trade flow, product
  category, value, unit, source table, source URL, and data status.
- Check that every category has 12 months in each fiscal year.

### Stage 2: analysis layer

- Calculate annual totals by flow, category, and fiscal year.
- Calculate year-on-year absolute and percentage changes.
- Preserve July-June ordering in every table and chart.
- Keep the calculation in one Python script so the paper and app use the same
  logic.

### Stage 3: visual layer

- Paper figures: static, labelled, readable in a PDF.
- Showcase figures: interactive Plotly charts with hover values and filters.
- Use separate scales or small multiples because garments, machinery, and
  smaller categories have very different magnitudes.

### Stage 4: academic report

- Fill the IEEE template with Title, Abstract, Keywords, Introduction,
  Research Question, Related Work, Data and Methods, Results, Discussion,
  Limitations, Conclusion, and References.
- Explain every figure in prose.
- State that the results are descriptive and do not prove causation.

### Stage 5: repository

```text
bangladesh-trade-project/
├── app.py
├── analyze_trade_categories.py
├── build_trade_category_dataset.py
├── requirements.txt
├── README.md
├── bangladesh_trade_category_monthly_FY2024-25_FY2025-26.csv
├── bangladesh_trade_category_summary.csv
├── bangladesh_trade_category_trends.png
├── bangladesh_trade_category_monthly_trends.png
└── report/
    ├── bangladesh_trade_ieee_draft.docx
    └── bangladesh_trade_ieee_draft.pdf
```

The current working folder keeps the data and generated figures beside the
scripts so that a beginner can run the commands without changing paths. The
`report/` folder contains the document outputs.

### Stage 6: showcase application

The first dashboard version should contain:

1. Overview: title, scope, source, observation count, and key findings.
2. Annual comparison: export/import selector and category bars.
3. Monthly trends: category selector, fiscal-year lines, and July-June order.
4. Data explorer: filterable table and CSV download.
5. Methods and limitations: definitions, formula, source, and caveats.

Use Plotly for hover labels, filters, and optional animation. Keep the app
visual style restrained so the charts remain useful for an academic audience.

### Stage 7: deployment

- Test locally with `streamlit run app.py`.
- Add `streamlit`, `pandas`, `numpy`, `matplotlib`, and `plotly` to
  `requirements.txt`.
- Push the repository to GitHub.
- Deploy the repository entrypoint through Streamlit Community Cloud.
- Add the repository URL and app URL to the README.
- Keep the PDF, script, and dataset as the primary submission files.

Deployment is account-gated: the local repository is prepared and committed,
but publishing requires a GitHub repository/account and the user's explicit
authorization to upload the project files.

## Completion checklist

- [x] Research question is visible in the report draft.
- [x] CSV, script, and report draft use the same 288 observations.
- [x] Dataset audit confirms zero missing values, 24 complete category-year groups, and July-June month order.
- [x] Every static chart has a title, labelled axes, unit, and written interpretation.
- [x] Annual totals and year-on-year percentages are reproducible.
- [x] Data source and limitations are cited.
- [ ] Report is exported to PDF from the IEEE template.
- [x] Analysis scripts compile and run with the current local dependencies.
- [x] Optional app reads the same CSV and does not duplicate or alter the data.
- [x] IEEE-style PDF draft and editable DOCX draft have been generated.
- [x] PDF draft rendered and inspected as a three-page A4 document.
- [x] `test_app_smoke.py` passes with no exceptions; Export filtering returns 96 observations.
- [x] `run_project.ps1` rebuilds the dataset, figures, report outputs, and smoke test in sequence.
- [ ] GitHub and Streamlit links are included only as showcase resources.
