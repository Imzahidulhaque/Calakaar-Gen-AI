import streamlit as st

from components.ui import page_header
from utils.data import get_active_data, preferred_category, preferred_measure


page_header(
    "Business intelligence",
    "Performance analysis",
    "Filter the selected dataset and compare recorded results.",
    ":material/analytics:",
)

data, source_name = get_active_data()
measure = preferred_measure(data)
category = preferred_category(data)

if measure is None:
    st.warning("Add a CSV containing at least one numeric field.")
    st.stop()

with st.container(horizontal=True):
    region_columns = [
        column
        for column in data.columns
        if "region" in str(column).lower() or "market" in str(column).lower()
    ]
    if region_columns:
        region = st.selectbox(
            "Region",
            ["All"]
            + sorted(data[region_columns[0]].dropna().astype(str).unique()),
            key="bi_region",
        )
        filtered = (
            data.copy()
            if region == "All"
            else data[data[region_columns[0]].astype(str) == region]
        )
    else:
        filtered = data.copy()
    category_filter = st.pills(
        "Category",
        ["All"]
        + (
            sorted(filtered[category].dropna().astype(str).unique())
            if category
            else []
        ),
        default="All",
        key="bi_category",
    )

if category and category_filter and category_filter != "All":
    filtered = filtered[filtered[category].astype(str) == category_filter]

st.caption(f"Source: {source_name} · Values use the source's units.")
st.metric(
    f"Filtered {measure}",
    f"{filtered[measure].sum():,.2f}".removesuffix(".00"),
    border=True,
)

if category:
    grouped = (
        filtered.groupby(category, dropna=False, as_index=False)[measure]
        .sum()
        .sort_values(measure, ascending=False)
    )
    with st.card("Performance breakdown", icon=":material/bar_chart:"):
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis"},
                "dataset": {"source": grouped},
                "xAxis": {"type": "category"},
                "yAxis": {"type": "value", "name": measure},
                "series": [{"type": "bar", "encode": {"x": category, "y": measure}}],
            },
            alt=f"Filtered {measure} by {category}",
        )

with st.card("Filtered data", icon=":material/table:"):
    st.dataframe(filtered, hide_index=True, alt="Filtered business data")
