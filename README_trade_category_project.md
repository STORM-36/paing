# Bangladesh export and import trends: category dataset

This folder contains the working data and Python analysis for project topic 56.
The dataset uses two complete fiscal years, FY2024-25 and FY2025-26, with July
through June in fiscal-year order. Values are reported in million BDT (million
Taka).

The historical tables in the official BBS June 2026 release provide 12
consistently comparable product series: four exports and eight imports. The
dataset therefore has 288 observations (12 categories x 12 months x 2 years).
This is a defensible category-level scope for the paper. If the assignment
later requires 20-30 categories, add another source only after confirming that
it has the same monthly coverage and unit definition.

## Files

- `bangladesh_trade_category_monthly_FY2024-25_FY2025-26.csv` is the clean data file.
- `analyze_trade_categories.py` creates the annual summary and two PNG charts.
- `bangladesh_trade_category_summary.csv` contains annual totals and year-on-year change.
- `bangladesh_trade_category_trends.png` compares annual totals by category.
- `bangladesh_trade_category_monthly_trends.png` shows each category month by month.
- `build_trade_category_dataset.py` rebuilds the CSV from the transcribed official values.

## Run the analysis

1. Install Python 3 if it is not already installed.
2. Open PowerShell in this folder.
3. Run `python analyze_trade_categories.py`.
4. Open the two PNG files and the summary CSV.

The script needs `pandas` and `matplotlib`. If Python reports that either is
missing, run `python -m pip install pandas matplotlib` once.

## Source

Bangladesh Bureau of Statistics, *Foreign Trade Statistics (FTS), June 2026,
Series No. 233*, Tables 5-11:

https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2026/8/e3463caf-4c49-4455-b15b-f7b3d1301e60.pdf

The CSV keeps the source report, table number, URL, unit, and data-status fields
on every row so that each value remains traceable for the paper.

## Optional interactive showcase

`app.py` reads the same CSV and provides filters, annual comparisons, monthly
trend charts, an optional month animation, a data explorer, and a methods page.
Run it locally with:

```powershell
python -m pip install -r requirements.txt
streamlit run app.py
```

For deployment, place this folder in a GitHub repository and select `app.py` as
the Streamlit Community Cloud entrypoint. The PDF report and the Python analysis
script remain the primary academic deliverables.
