"""Create a readable IEEE-style PDF draft from the project findings."""

from pathlib import Path
import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


HERE = Path(__file__).parent
REPORT_DIR = HERE / "report"
OUTPUT = REPORT_DIR / "bangladesh_trade_ieee_draft.pdf"
ANNUAL_CHART = HERE / "bangladesh_trade_category_trends.png"
MONTHLY_CHART = HERE / "bangladesh_trade_category_monthly_trends.png"

from report_identity import AUTHOR_NAME, AFFILIATION, COURSE_NAME, author_lines
from xml.sax.saxutils import escape

PAGE_W, PAGE_H = A4
MARGIN = 0.55 * inch
GUTTER = 0.22 * inch
BODY_W = PAGE_W - 2 * MARGIN
COL_W = (BODY_W - GUTTER) / 2


def build_styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "PaperTitle", parent=base["Title"], fontName="Helvetica-Bold",
            fontSize=17, leading=20, alignment=TA_CENTER, spaceAfter=10,
        ),
        "author": ParagraphStyle(
            "Author", parent=base["Normal"], fontName="Helvetica",
            fontSize=9, leading=11, alignment=TA_CENTER, spaceAfter=8,
        ),
        "abstract": ParagraphStyle(
            "Abstract", parent=base["BodyText"], fontName="Helvetica",
            fontSize=8.5, leading=10.2, alignment=TA_JUSTIFY, spaceAfter=5,
        ),
        "keywords": ParagraphStyle(
            "Keywords", parent=base["BodyText"], fontName="Helvetica-Oblique",
            fontSize=8.5, leading=10.2, spaceAfter=6,
        ),
        "heading": ParagraphStyle(
            "Heading", parent=base["Heading2"], fontName="Helvetica-Bold",
            fontSize=9.5, leading=11, spaceBefore=5, spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "Body", parent=base["BodyText"], fontName="Helvetica",
            fontSize=8.5, leading=10.2, alignment=TA_JUSTIFY, spaceAfter=4,
        ),
        "caption": ParagraphStyle(
            "Caption", parent=base["Normal"], fontName="Helvetica",
            fontSize=7.5, leading=8.5, alignment=TA_CENTER, spaceBefore=2, spaceAfter=5,
        ),
        "reference": ParagraphStyle(
            "Reference", parent=base["BodyText"], fontName="Helvetica",
            fontSize=7.5, leading=8.5, leftIndent=10, firstLineIndent=-10, spaceAfter=3,
        ),
        "table": ParagraphStyle(
            "Table", parent=base["Normal"], fontName="Helvetica",
            fontSize=7.2, leading=8.2, alignment=TA_CENTER,
        ),
    }


def h(styles, number, title):
    return Paragraph(f"{number}. {title.upper()}", styles["heading"])


def p(styles, text):
    return Paragraph(text, styles["body"])


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.drawCentredString(PAGE_W / 2, 0.28 * inch, str(doc.page))
    canvas.restoreState()


def build_pdf():
    REPORT_DIR.mkdir(exist_ok=True)
    styles = build_styles()
    first_frame = Frame(MARGIN, MARGIN, BODY_W, PAGE_H - 2 * MARGIN, id="first", topPadding=0, bottomPadding=0)
    left_frame = Frame(MARGIN, MARGIN, COL_W, PAGE_H - 2 * MARGIN, id="left", topPadding=0, bottomPadding=0)
    right_frame = Frame(MARGIN + COL_W + GUTTER, MARGIN, COL_W, PAGE_H - 2 * MARGIN, id="right", topPadding=0, bottomPadding=0)
    doc = BaseDocTemplate(
        str(OUTPUT), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=MARGIN, title="Bangladesh Trade Trends",
        author=AUTHOR_NAME,
    )
    doc.addPageTemplates([
        PageTemplate(id="First", frames=[first_frame], onPage=add_page_number),
        PageTemplate(id="TwoCol", frames=[left_frame, right_frame], onPage=add_page_number),
    ])

    story = []
    story.append(Paragraph(
        "Monthly and Annual Export and Import Trends in Bangladesh: A Category-Level Analysis of FY2024-25 and FY2025-26",
        styles["title"],
    ))
    story.append(Paragraph(
        "<br/>".join(escape(line) for line in author_lines()),
        styles["author"],
    ))
    story.append(Paragraph(
        "<b>Abstract—</b>This study examines reported export and import values for selected product categories in Bangladesh across FY2024-25 and FY2025-26. The analysis uses 288 monthly observations from the Bangladesh Bureau of Statistics Foreign Trade Statistics June 2026 release. The dataset contains four export categories and eight import categories, measured in million Bangladeshi Taka and ordered from July through June. Python, pandas, NumPy, and Matplotlib were used to calculate annual totals, year-on-year changes, and monthly patterns. Selected export values increased by 0.58% between the two fiscal years, while selected import values increased by 3.24%. Knitted ready-made garments remained the largest export category, although its annual value declined slightly. Machinery and parts remained the largest selected import category and increased by 9.67%. The results describe reported trade movements and do not establish causal relationships.",
        styles["abstract"],
    ))
    story.append(Paragraph("<b>Keywords—</b> Bangladesh, exports, imports, trade value, Python, pandas, NumPy, secondary data", styles["keywords"]))
    story.append(NextPageTemplate("TwoCol"))
    story.append(PageBreak())

    story.extend([
        h(styles, "I", "Introduction"),
        p(styles, "Export and import activity affects production, employment, foreign exchange requirements, input availability, and business planning in Bangladesh. A single national trade total can hide different movements across product categories. Garment exports, food imports, machinery imports, and raw-material imports can follow different monthly patterns. Category-level analysis therefore helps describe which parts of reported trade changed during a fiscal year."),
        p(styles, "This project focuses on two complete fiscal years and uses a consistent set of official product series. The analysis is intentionally descriptive. It summarizes changes in reported values and does not attempt to identify the economic causes of those changes."),
        h(styles, "II", "Research Question"),
        p(styles, "How did the monthly values and annual totals of selected export and import product categories in Bangladesh change between FY2024-25 and FY2025-26? The supporting comparisons identify categories that increased or decreased and the monthly peaks and declines visible in the two fiscal years."),
        h(styles, "III", "Related Work"),
        p(styles, "Bangladesh Bureau of Statistics publishes Foreign Trade Statistics from customs-based trade reporting and presents commodity-level export and import information. Bangladesh Bank also publishes balance-of-payments and external-sector statistics that provide a macroeconomic context for interpreting trade movements. This project complements those official statistical outputs by organizing selected monthly category series into a reproducible Python analysis and by presenting annual and month-by-month comparisons in one workflow [1], [2]."),
        h(styles, "IV", "Data and Methods"),
        p(styles, "The primary source is the Bangladesh Bureau of Statistics, Foreign Trade Statistics, June 2026 release, Series No. 233, Tables 5–11 [1]. The tables report monthly values in million Taka for FY2023-24 through FY2025-26. This study uses FY2024-25 and FY2025-26 only."),
        p(styles, "The dataset contains 12 product series. Exports include knitted ready-made garments, non-knitted ready-made garments, raw hides/skins/leather, and shrimps/prawn. Imports include machinery/parts, electrical machinery, soya bean, palm oil, rice, wheat, iron/steel, and plastics/articles. There are 12 months for each category in each fiscal year, producing 288 observations. Values are ordered July through June."),
        p(styles, "The source values were entered into a long-format CSV with one observation per category, fiscal year, and month. Each row retains the trade flow, product category, value, unit, source table, source URL, and data-status fields. Pandas and NumPy were used for grouping and calculations. Matplotlib was used for static figures suitable for the report."),
        p(styles, "Annual value is the sum of the twelve monthly values. Year-on-year percentage change is calculated as (FY2025-26 value − FY2024-25 value) / FY2024-25 value × 100."),
        h(styles, "V", "Results"),
        p(styles, "Selected export values increased from 4,811,510 million BDT in FY2024-25 to 4,839,592 million BDT in FY2025-26, an increase of approximately 0.58%. Selected import values increased from 2,902,128 million BDT to 2,996,310 million BDT, an increase of approximately 3.24%."),
    ])

    table_data = [
        [Paragraph("Category", styles["table"]), Paragraph("FY2024-25", styles["table"]), Paragraph("FY2025-26", styles["table"]), Paragraph("Change", styles["table"])],
        [Paragraph("Knitted garments export", styles["table"]), Paragraph("2,558,699", styles["table"]), Paragraph("2,547,874", styles["table"]), Paragraph("−0.42%", styles["table"])],
        [Paragraph("Non-knitted garments export", styles["table"]), Paragraph("2,199,743", styles["table"]), Paragraph("2,236,818", styles["table"]), Paragraph("+1.69%", styles["table"])],
        [Paragraph("Machinery and parts import", styles["table"]), Paragraph("640,413", styles["table"]), Paragraph("702,334", styles["table"]), Paragraph("+9.67%", styles["table"])],
        [Paragraph("Soya bean import", styles["table"]), Paragraph("217,637", styles["table"]), Paragraph("177,805", styles["table"]), Paragraph("−18.30%", styles["table"])],
        [Paragraph("Wheat import", styles["table"]), Paragraph("224,772", styles["table"]), Paragraph("258,499", styles["table"]), Paragraph("+15.00%", styles["table"])],
    ]
    result_table = Table(table_data, colWidths=[COL_W * 0.42, COL_W * 0.19, COL_W * 0.19, COL_W * 0.20], repeatRows=1)
    result_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E2F3")),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#999999")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(KeepTogether([result_table, Paragraph("TABLE I. SELECTED ANNUAL CATEGORY VALUES (MILLION BDT)", styles["caption"])]))
    story.extend([
        p(styles, "Knitted ready-made garments remained the largest selected export series, although its annual value declined by 0.42%. Non-knitted garments, raw hides/skins/leather, and shrimps/prawn increased. Machinery and parts remained the largest selected import series and increased by 9.67%. Wheat increased by 15.00%, while soya bean and rice decreased by 18.30% and 12.85%, respectively."),
    ])

    for image_path, caption in [
        (ANNUAL_CHART, "Fig. 1. Annual reported trade value by selected category."),
        (MONTHLY_CHART, "Fig. 2. Monthly reported trade values in July–June fiscal order."),
    ]:
        image = Image(str(image_path), width=COL_W, height=COL_W * 0.70)
        story.extend([image, Paragraph(caption, styles["caption"])])
    story.extend([
        p(styles, "The monthly figure shows that categories do not move together. Garment series are much larger than the other selected export series, while machinery, rice, soya bean, and wheat show different import timing across the two fiscal years. The charts support comparisons of timing and magnitude but do not identify whether a movement was caused by prices, quantities, exchange rates, policy, production, or demand."),
        h(styles, "VI", "Discussion"),
        p(styles, "The selected categories experienced uneven change rather than a common increase. The export group was broadly stable because the largest garment series moved in opposite directions. The selected import group grew faster, with machinery, electrical machinery, and wheat contributing positive annual changes. The large decreases in soya bean and rice show why a single import total can conceal category-level movements."),
        p(styles, "For business users, category-level monitoring is more informative than reading one aggregate trend. Export-oriented firms can monitor garment and seafood movements separately, while manufacturers and food-related businesses can monitor machinery, wheat, rice, soya bean, and palm oil as separate procurement signals."),
        h(styles, "VII", "Limitations"),
        p(styles, "The analysis uses 12 selected categories rather than the complete universe of Bangladesh exports and imports. It covers only two fiscal years, and values are nominal million BDT rather than inflation-adjusted. The data does not separate changes in quantities from changes in prices. Finally, the analysis is descriptive and cannot prove that one variable caused another."),
        h(styles, "VIII", "Conclusion"),
        p(styles, "Between FY2024-25 and FY2025-26, the selected export categories increased by approximately 0.58%, while the selected import categories increased by approximately 3.24%. Knitted ready-made garments remained the largest selected export category, and machinery and parts remained the largest selected import category. The category and monthly charts show that aggregate movement hides important differences across products. A reproducible Python workflow makes those differences visible and provides a clear basis for the optional interactive showcase."),
        h(styles, "", "References"),
        Paragraph("[1] Bangladesh Bureau of Statistics, <i>Foreign Trade Statistics (FTS), June 2026, Series No. 233</i>, Tables 5–11. [Online]. Available: <link href='https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2026/8/e3463caf-4c49-4455-b15b-f7b3d1301e60.pdf' color='blue'>BBS report</link>.", styles["reference"]),
        Paragraph("[2] Bangladesh Bank, <i>Balance of Payments and External Sector Statistics</i>. [Online]. Available: <link href='https://www.bb.org.bd/en/index.php/econdata/bopindex' color='blue'>Bangladesh Bank statistics</link>.", styles["reference"]),
    ])

    doc.build(story)
    print(f"PDF written to {OUTPUT}")


if __name__ == "__main__":
    build_pdf()
