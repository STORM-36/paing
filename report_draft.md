# Monthly and Annual Export and Import Trends in Bangladesh: A Category-Level Analysis of FY2024-25 and FY2025-26

Author: Thay Thay Wong  
Program: BBA in Accounting, Department of Accounting  
Institution: Daffodil International University  
Semester: 5th semester  
Course: Application of Python in Business (0613-201)  
Course teacher: S.K.M Shadekul Islam

## Abstract

This study examines reported export and import values for selected product
categories in Bangladesh across FY2024-25 and FY2025-26. The analysis uses 288
monthly observations from the Bangladesh Bureau of Statistics Foreign Trade
Statistics June 2026 release. The dataset contains four export categories and
eight import categories, measured in million Bangladeshi Taka and ordered from
July through June. Python, pandas, NumPy, and Matplotlib were used to calculate
annual totals, year-on-year changes, and monthly patterns. Selected export
values increased by 0.58% between the two fiscal years, while selected import
values increased by 3.24%. Knitted ready-made garments remained the largest
export category, although its annual value declined slightly. Machinery and
parts remained the largest selected import category and increased by 9.67%.
The results describe reported trade movements and do not establish causal
relationships.

## Keywords

Bangladesh, exports, imports, trade value, Python, pandas, NumPy, secondary data

## I. Introduction

Export and import activity affects production, employment, foreign exchange
requirements, input availability, and business planning in Bangladesh. A single
national trade total can hide different movements across product categories.
For example, garment exports, food imports, machinery imports, and raw-material
imports can follow different monthly patterns. Category-level analysis therefore
helps describe which parts of reported trade changed during a fiscal year.

This project focuses on two complete fiscal years and uses a consistent set of
officially reported product series. The analysis is intentionally descriptive.
It summarizes changes in reported values and does not attempt to identify the
economic causes of those changes.

## II. Research Question

How did the monthly values and annual totals of selected export and import
product categories in Bangladesh change between FY2024-25 and FY2025-26?

The analysis addresses three supporting questions:

1. Which selected export categories increased or decreased between the two
   fiscal years?
2. Which selected import categories changed most in annual value?
3. Which monthly peaks and declines are visible in the two fiscal years?

## III. Related Work

Bangladesh Bureau of Statistics publishes Foreign Trade Statistics from
customs-based trade reporting and presents commodity-level export and import
information. Bangladesh Bank also publishes balance-of-payments and external
sector statistics, which provide a macroeconomic context for interpreting trade
movements. This project complements those official statistical outputs by
organizing selected monthly category series into a reproducible Python analysis
and by presenting annual and month-by-month comparisons in one workflow.

## IV. Data and Methods

### A. Data source and scope

The primary source is the Bangladesh Bureau of Statistics, *Foreign Trade
Statistics (FTS), June 2026 release, Series No. 233*, Tables 5-11 [1]. The
tables report monthly values in million Taka for FY2023-24 through FY2025-26.
This study uses FY2024-25 and FY2025-26 only.

The dataset contains 12 product series:

- Exports: readymade garments (knitted), readymade garments (not knitted), raw
  hides/skins/leather, and shrimps/prawn.
- Imports: machinery/parts, electrical machinery, soya bean, palm oil, rice,
  wheat, iron/steel, and plastics/articles.

There are 12 months for each category in each fiscal year, producing 288
observations. The fiscal month order is July, August, September, October,
November, December, January, February, March, April, May, and June.

### B. Preparation

The source values were entered into a long-format CSV with one observation per
category, fiscal year, and month. Each row retains the trade flow, product
category, value, unit, source table, source URL, and data-status fields. The
month field is treated as an ordered categorical variable so that January is
not placed before July in charts.

### C. Calculations

The annual value for a category is the sum of its twelve monthly values:

```text
Annual value = sum of July through June monthly values
```

The year-on-year percentage change is calculated as:

```text
Year-on-year change (%) =
(FY2025-26 value - FY2024-25 value) / FY2024-25 value x 100
```

The analysis was implemented with pandas and NumPy. Matplotlib was used for
static figures suitable for the IEEE report. An optional Streamlit application
uses the same CSV and calculation definitions for interactive exploration.

## V. Results

### A. Annual category comparison

Selected export values increased from 4,811,510 million BDT in FY2024-25 to
4,839,592 million BDT in FY2025-26, an increase of approximately 0.58%.
Selected import values increased from 2,902,128 million BDT to 2,996,310
million BDT, an increase of approximately 3.24%.

Among exports, knitted ready-made garments remained the largest selected series.
Its annual value declined from 2,558,699 million BDT to 2,547,874 million BDT,
or 0.42%. Non-knitted ready-made garments increased by 1.69%. Raw
hides/skins/leather increased by 7.04%, and shrimps/prawn increased by 1.97%.

Among imports, machinery and parts remained the largest selected series and
increased by 9.67%. Electrical machinery increased by 6.78%, wheat increased by
15.00%, and iron and steel increased by 3.61%. Soya bean decreased by 18.30%,
rice decreased by 12.85%, and palm oil decreased slightly by 0.96%.

### B. Monthly patterns

The monthly figure shows that categories do not move together. The two garment
series remain much larger than the other selected export series, while their
monthly peaks and declines occur at different levels across the two years. The
import categories also show different timing: machinery has large monthly
movements, rice has a strong FY2024-25 peak in March, and soya bean has a large
FY2024-25 March value that is not repeated in FY2025-26.

These charts support comparisons of timing and magnitude. They do not identify
whether a movement was caused by prices, quantities, exchange rates, policy,
production, or demand.

## VI. Discussion

The results show that the selected categories experienced uneven change rather
than a common increase. The export group was broadly stable because the largest
garment series moved in opposite directions: knitted garments declined slightly
while non-knitted garments increased. The selected import group grew faster,
with machinery, electrical machinery, and wheat contributing positive annual
changes. The large decreases in soya bean and rice show why a single import
total can conceal category-level movements.

For business users, the findings suggest that category-level monitoring is more
informative than reading one aggregate trend. Export-oriented firms can monitor
garment and seafood movements separately, while manufacturers and food-related
businesses can monitor machinery, wheat, rice, soya bean, and palm oil as
separate procurement signals.

## VII. Limitations

First, the analysis uses 12 selected categories rather than the complete
universe of Bangladesh exports and imports. Second, it covers only two fiscal
years, so the findings should not be treated as a long-term structural trend.
Third, all values are nominal million BDT and are not adjusted for inflation or
exchange-rate effects. Fourth, the data does not separate changes in quantities
from changes in prices. Finally, the analysis is descriptive and cannot prove
that one variable caused another.

## VIII. Conclusion

Between FY2024-25 and FY2025-26, the selected export categories were broadly
stable, increasing by approximately 0.58%, while the selected import categories
increased by approximately 3.24%. Knitted ready-made garments remained the
largest selected export category, and machinery and parts remained the largest
selected import category. The category and monthly charts show that the overall
movement hides important differences across products. A reproducible Python
workflow makes those differences visible and provides a clear basis for the
IEEE report and the optional interactive showcase.

## References

[1] Bangladesh Bureau of Statistics, *Foreign Trade Statistics (FTS), June
2026, Series No. 233*, Tables 5-11. [Online]. Available:
https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2026/8/e3463caf-4c49-4455-b15b-f7b3d1301e60.pdf

[2] Bangladesh Bank, “Balance of Payments and External Sector Statistics.”
[Online]. Available: https://www.bb.org.bd/en/index.php/econdata/bopindex
