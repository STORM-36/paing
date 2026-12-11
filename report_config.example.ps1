# Copy these settings into PowerShell, replacing the placeholder values.
# They are read by build_ieee_report.py and build_ieee_pdf.py.

$env:TRADE_REPORT_AUTHOR = "Your full name"
$env:TRADE_REPORT_AFFILIATION = "Department, Institution, City, Country"
$env:TRADE_REPORT_COURSE = "Python in Business Applications"

python build_ieee_report.py
python build_ieee_pdf.py
