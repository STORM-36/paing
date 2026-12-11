"""Interactive Streamlit showcase for the Bangladesh trade project."""

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


DATA_FILE = Path(__file__).with_name(
    "bangladesh_trade_category_monthly_FY2024-25_FY2025-26.csv"
)
SOURCE_URL = (
    "https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/"
    "axvjbnqprylg/b/V2Ministry/o/office-bbs/2026/8/"
    "e3463caf-4c49-4455-b15b-f7b3d1301e60.pdf"
)
MONTH_ORDER = [
    "July", "August", "September", "October", "November", "December",
    "January", "February", "March", "April", "May", "June",
]


st.set_page_config(
    page_title="Bangladesh Trade Trends",
    page_icon="📊",
    layout="wide",
)


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    data["month"] = pd.Categorical(
        data["month"], categories=MONTH_ORDER, ordered=True
    )
    data["fiscal_year"] = pd.Categorical(
        data["fiscal_year"],
        categories=["FY2024-25", "FY2025-26"],
        ordered=True,
    )
    return data.sort_values(["trade_flow", "product_category", "fiscal_year", "month_number"])


def format_million_bdt(value):
    return f"{value:,.0f} million BDT"


data = load_data()
all_flows = list(data["trade_flow"].drop_duplicates())
all_years = list(data["fiscal_year"].cat.categories)
all_categories = list(data["product_category"].drop_duplicates())

st.title("Bangladesh Export and Import Trends")
st.caption(
    "Category-level analysis of FY2024-25 and FY2025-26 | "
    "Monthly values in million BDT"
)

with st.sidebar:
    st.header("Filters")
    selected_flows = st.multiselect("Trade flow", all_flows, default=all_flows)
    selected_years = st.multiselect("Fiscal year", all_years, default=all_years)
    selected_categories = st.multiselect(
        "Product category", all_categories, default=all_categories
    )
    st.divider()
    st.markdown("**Source**")
    st.markdown(f"[BBS Foreign Trade Statistics]({SOURCE_URL})")

filtered = data[
    data["trade_flow"].isin(selected_flows)
    & data["fiscal_year"].isin(selected_years)
    & data["product_category"].isin(selected_categories)
].copy()

if filtered.empty:
    st.warning("Select at least one trade flow, fiscal year, and product category.")
    st.stop()

st.info(
    "This showcase uses official secondary data. It describes reported trade values "
    "and does not establish causal relationships."
)

total_value = filtered["value_million_bdt"].sum()
category_count = filtered["product_category"].nunique()
observation_count = len(filtered)

annual = (
    filtered.groupby(["trade_flow", "product_category", "fiscal_year"], observed=True)
    .agg(annual_value_million_bdt=("value_million_bdt", "sum"))
    .reset_index()
)

if len(selected_years) == 2:
    year_totals = (
        filtered.groupby(["trade_flow", "fiscal_year"], observed=True)["value_million_bdt"]
        .sum()
        .unstack(fill_value=0)
    )
    overall_change = year_totals.get("FY2025-26", pd.Series(dtype=float)).sum() - year_totals.get(
        "FY2024-25", pd.Series(dtype=float)
    ).sum()
    prior_total = year_totals.get("FY2024-25", pd.Series(dtype=float)).sum()
    overall_change_pct = np.nan if prior_total == 0 else overall_change / prior_total * 100
else:
    overall_change_pct = np.nan

kpi_1, kpi_2, kpi_3, kpi_4 = st.columns(4)
kpi_1.metric("Filtered trade value", format_million_bdt(total_value))
kpi_2.metric("Categories", f"{category_count}")
kpi_3.metric("Observations", f"{observation_count}")
kpi_4.metric(
    "Selected-year change",
    "n.a." if np.isnan(overall_change_pct) else f"{overall_change_pct:+.2f}%",
)

overview_tab, monthly_tab, annual_tab, data_tab, methods_tab = st.tabs(
    ["Overview", "Monthly trends", "Annual comparison", "Data explorer", "Methods"]
)

with overview_tab:
    st.subheader("Selected categories")
    overview = annual.copy()
    overview["label"] = overview["trade_flow"] + ": " + overview["product_category"]
    fig = px.bar(
        overview,
        x="product_category",
        y="annual_value_million_bdt",
        color="fiscal_year",
        facet_row="trade_flow",
        barmode="group",
        category_orders={"fiscal_year": all_years, "product_category": all_categories},
        labels={
            "annual_value_million_bdt": "Annual value (million BDT)",
            "product_category": "Product category",
            "fiscal_year": "Fiscal year",
        },
        title="Annual reported trade value by category",
    )
    fig.update_xaxes(tickangle=30)
    fig.update_layout(height=650, legend_title_text="Fiscal year")
    st.plotly_chart(fig, width="stretch")

with monthly_tab:
    st.subheader("Monthly category movement")
    monthly_fig = px.line(
        filtered,
        x="month",
        y="value_million_bdt",
        color="fiscal_year",
        facet_col="product_category",
        facet_col_wrap=2,
        facet_row="trade_flow" if len(selected_flows) > 1 else None,
        markers=True,
        category_orders={"month": MONTH_ORDER, "fiscal_year": all_years},
        labels={
            "value_million_bdt": "Monthly value (million BDT)",
            "month": "Fiscal month",
            "fiscal_year": "Fiscal year",
        },
        title="Monthly values in fiscal-year order",
    )
    monthly_fig.update_xaxes(tickangle=35)
    monthly_fig.update_layout(height=850)
    st.plotly_chart(monthly_fig, width="stretch")

    st.subheader("Optional monthly animation")
    st.caption("Animation is for exploration. Use the static figures in the paper.")
    animation_data = filtered.copy()
    animation_fig = px.bar(
        animation_data,
        x="product_category",
        y="value_million_bdt",
        color="fiscal_year",
        animation_frame="month",
        facet_row="trade_flow" if len(selected_flows) > 1 else None,
        barmode="group",
        category_orders={"month": MONTH_ORDER, "fiscal_year": all_years},
        labels={
            "value_million_bdt": "Value (million BDT)",
            "product_category": "Product category",
        },
        title="Monthly category values",
    )
    animation_fig.update_layout(height=650)
    st.plotly_chart(animation_fig, width="stretch")

with annual_tab:
    st.subheader("Annual totals and year-on-year change")
    annual_table = annual.pivot_table(
        index=["trade_flow", "product_category"],
        columns="fiscal_year",
        values="annual_value_million_bdt",
        aggfunc="sum",
        observed=True,
    ).reset_index()
    if {"FY2024-25", "FY2025-26"}.issubset(annual_table.columns):
        annual_table["change_million_bdt"] = (
            annual_table["FY2025-26"] - annual_table["FY2024-25"]
        )
        annual_table["change_percent"] = np.where(
            annual_table["FY2024-25"] != 0,
            annual_table["change_million_bdt"] / annual_table["FY2024-25"] * 100,
            np.nan,
        )
    st.dataframe(
        annual_table.style.format(
            {column: "{:,.0f}" for column in annual_table.columns if column.startswith("FY")}
        ).format({"change_million_bdt": "{:,.0f}", "change_percent": "{:+.2f}%"}),
        width="stretch",
        hide_index=True,
    )

with data_tab:
    st.subheader("Filtered observations")
    st.dataframe(filtered, width="stretch", hide_index=True)
    st.download_button(
        "Download filtered CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="bangladesh_trade_filtered.csv",
        mime="text/csv",
    )

with methods_tab:
    st.subheader("Data and method")
    st.markdown(
        """
        **Source:** Bangladesh Bureau of Statistics, *Foreign Trade Statistics*,
        June 2026 release, Tables 5-11.

        **Coverage:** FY2024-25 and FY2025-26, July through June, 12 selected
        product categories, and 288 observations.

        **Calculation:** Annual totals are the sum of the twelve monthly values.
        Year-on-year change is `(FY2025-26 - FY2024-25) / FY2024-25 * 100`.

        **Limitations:** The dataset covers selected categories rather than all
        trade. Values are nominal million BDT. The analysis is descriptive and
        does not prove causes or forecast future values.
        """
    )
    st.markdown(f"**Official source:** [Open the BBS report]({SOURCE_URL})")
