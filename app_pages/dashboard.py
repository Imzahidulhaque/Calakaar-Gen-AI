import pandas as pd
import streamlit as st

from utils.data import (
    SAMPLE_FILE,
    detect_date_column,
    format_total,
    get_active_data,
    preferred_category,
    preferred_measure,
    read_csv_file,
)


uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"],
    help="Upload a table with column headers to analyze your own data.",
)
st.download_button(
    "Download sample sales CSV",
    data=SAMPLE_FILE.read_bytes(),
    file_name="sample_sales.csv",
    mime="text/csv",
)

if uploaded_file:
    try:
        data = read_csv_file(uploaded_file.getvalue())
        st.session_state["active_data"] = data
        st.session_state["active_source"] = uploaded_file.name
    except (
        UnicodeDecodeError,
        pd.errors.ParserError,
        pd.errors.EmptyDataError,
        ValueError,
    ) as error:
        st.error(f"Could not read {uploaded_file.name}: {error}")
        data = None
else:
    data, _ = get_active_data()

if data is None:
    st.stop()

numeric_measure = preferred_measure(data)
if numeric_measure is None:
    st.warning("This file has no numeric columns to summarize.")
    st.dataframe(data.head(20), hide_index=True, alt="Preview of the uploaded data")
    st.stop()

numeric_columns = data.select_dtypes(include="number").columns.tolist()
measure = st.selectbox(
    "Numeric field to analyze",
    numeric_columns,
    index=numeric_columns.index(numeric_measure),
)

source_name = st.session_state.get("active_source", "Sample sales data")
date_column = detect_date_column(data)
category_column = preferred_category(data)
customer_column = next(
    (
        column
        for column in data.columns
        if any(
            keyword in str(column).lower()
            for keyword in ("customer", "client", "account")
        )
    ),
    None,
)

total = float(data[measure].sum())
customer_count = (
    data[customer_column].nunique(dropna=True)
    if customer_column
    else len(data)
)
missing_count = int(data.isna().sum().sum())

with st.container(horizontal=True):
    st.metric(f"Total {measure}", format_total(total, measure), border=True)
    st.metric(
        "Unique customers" if customer_column else "Records",
        f"{customer_count:,}",
        border=True,
    )
    st.metric("Missing values", f"{missing_count:,}", border=True)

st.caption(
    f"Analyzing {source_name}: {len(data):,} rows and "
    f"{len(data.columns):,} columns."
)

chart_columns = st.columns(2)
if date_column:
    monthly = data.dropna(subset=[date_column]).copy()
    monthly["_period"] = monthly[date_column].dt.to_period("M").dt.to_timestamp()
    monthly = (
        monthly.groupby("_period", as_index=False)[measure]
        .sum()
        .sort_values("_period")
    )
    with chart_columns[0].card("Monthly trend", icon=":material/trending_up:"):
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis", "valueFormatter": "dollar"},
                "dataset": {"source": monthly},
                "xAxis": {"type": "category"},
                "yAxis": {"type": "value", "name": measure},
                "dataZoom": [{"type": "inside"}, {"type": "slider"}],
                "series": [
                    {
                        "type": "line",
                        "showSymbol": False,
                        "encode": {"x": "_period", "y": measure},
                    }
                ],
            },
            alt=f"Monthly {measure} trend",
        )

if category_column:
    grouped = (
        data.groupby(category_column, dropna=False, as_index=False)[measure]
        .sum()
        .sort_values(measure, ascending=False)
        .head(10)
    )
    column = chart_columns[1 if date_column else 0]
    with column.card("Top categories", icon=":material/bar_chart:"):
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis", "valueFormatter": "dollar"},
                "dataset": {"source": grouped},
                "xAxis": {"type": "category"},
                "yAxis": {"type": "value", "name": measure},
                "series": [
                    {
                        "type": "bar",
                        "encode": {"x": category_column, "y": measure},
                    }
                ],
            },
            alt=f"Top {category_column} values by {measure}",
        )

with st.card("Data preview", icon=":material/table:"):
    st.dataframe(data.head(20), hide_index=True, alt="Preview of the analyzed data")

if category_column:
    summary = data.groupby(category_column, dropna=False)[measure].sum()
    top_group = summary.idxmax()
    top_value = float(summary.max())
    st.info(
        f"{top_group} has the highest total {measure}: "
        f"{format_total(top_value, measure)}."
    )
