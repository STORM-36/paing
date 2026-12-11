# Submission checklist

## Required academic package

- [x] Replace the author and affiliation placeholders with the student-provided details.
- [x] Both report generators share the details in `report_identity.py`.
- [ ] Open `report/bangladesh_trade_ieee_draft.docx` in Word or LibreOffice.
- [ ] Check title, author block, figures, table, page count, and references.
- [ ] Export the checked document as `bangladesh_trade_ieee_final.pdf`.
- [ ] Submit the final PDF, `analyze_trade_categories.py`, and the CSV dataset.
- [ ] Include the official BBS source link and the retrieval note in the report.

## Reproducibility check

From this folder, run:

```powershell
python build_trade_category_dataset.py
python analyze_trade_categories.py
```

The commands must recreate the 288-row CSV, annual summary, and two static
figures without manual spreadsheet calculations.

For a complete rebuild, run `./run_project.ps1`. It executes the dataset build,
analysis, report generation, PDF generation, and Streamlit smoke test in order.

## Optional showcase package

- [ ] Install the packages in `requirements.txt`.
- [ ] Run `streamlit run app.py` locally and check every tab and filter.
- [ ] Run `python test_app_smoke.py` after installing the requirements.
- [ ] Push the folder to GitHub only when you are ready to make it public.
- [ ] Deploy `app.py` on Streamlit Community Cloud, if desired.
- [ ] Add the repository and app links to `README.md` and the report as
  optional resources.

The app is supplementary. The PDF, Python analysis, and dataset remain the
assessed submission.

The automated Streamlit smoke test has already passed: the app rendered five
tabs with no exceptions, and the Export filter returned the expected 96 rows.
