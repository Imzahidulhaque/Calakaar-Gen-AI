import pandas as pd
import streamlit as st

from components.ui import page_header
from utils.data import (
    SAMPLE_FILE,
    detect_date_column,
    format_total,
    get_active_data,
    preferred_category,
    preferred_measure,
    read_csv_file,
)


page_header(
    "Business overview",
    "Command Centre",
    "Understand the selected data, then choose a useful next step.",
    ":material/dashboard:",
)

with st.container(horizontal=True, vertical_alignment="center"):
    with st.container():
        st.markdown("#### Your business, at a glance")
        st.caption(
            "Start with the numbers you have. Find the next question worth asking."
        )
    st.page_link(
        "app_pages/generative_ai.py",
        label="Ask CALAKAAR",
        icon=":material/chat:",
        width="content",
    )
    st.page_link(
        "app_pages/business_intelligence.py",
        label="Explore performance",
        icon=":material/analytics:",
        width="content",
    )

if notice := st.session_state.pop("dataset_notice", None):
    st.success(notice)

data, source_name = get_active_data()
if data is None:
    st.stop()

measure = preferred_measure(data)
if measure is None:
    st.warning(
        "This file has no numeric fields to summarize. Add a numeric sales or units column.",
        title="No numeric measure found",
    )
    st.dataframe(data.head(20), hide_index=True, alt="Rows in the selected dataset")
    st.stop()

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
missing_count = int(data.isna().sum().sum())
category_summary = (
    data.groupby(category_column, dropna=False)[measure].sum().sort_values(
        ascending=False
    )
    if category_column
    else None
)

source_label = "Sample data" if source_name == "Sample sales data" else "Session upload"
with st.container(horizontal=True, vertical_alignment="center"):
    st.badge(source_label, icon=":material/database:", color="blue")
    st.caption(
        f"{source_name} · {len(data):,} rows · {len(data.columns):,} columns"
    )
st.caption("Values use the source's units. No currency is inferred or converted.")

with st.grid(4, gap="medium"):
    st.metric(f"Total {measure}", format_total(total), border=True)
    st.metric("Rows analyzed", f"{len(data):,}", border=True)
    if customer_column:
        customer_count = data[customer_column].nunique(dropna=True)
        st.metric("Unique customers", f"{customer_count:,}", border=True)
    st.metric("Missing cells", f"{missing_count:,}", border=True)

st.subheader("Performance", icon=":material/insights:")
trend_col, category_chart_col = st.columns(2)

if date_column:
    monthly = data.dropna(subset=[date_column]).copy()
    monthly["Period"] = monthly[date_column].dt.to_period("M").dt.to_timestamp()
    monthly = (
        monthly.groupby("Period", as_index=False)[measure]
        .sum()
        .sort_values("Period")
    )
    with trend_col.card(
        "Sales over time",
        icon=":material/trending_up:",
        caption=f"Monthly total of {measure}",
    ):
        if monthly.empty:
            st.caption("No valid dates are available for this trend.")
        else:
            st.echarts_chart(
                {
                    "tooltip": {"trigger": "axis"},
                    "dataset": {"source": monthly},
                    "xAxis": {"type": "category"},
                    "yAxis": {"type": "value", "name": measure},
                    "series": [
                        {
                            "type": "line",
                            "showSymbol": False,
                            "encode": {"x": "Period", "y": measure},
                        }
                    ],
                },
                alt=f"Monthly {measure} trend from the selected dataset",
            )
else:
    with trend_col.card(
        "Sales over time",
        icon=":material/trending_up:",
        caption="A date column is needed to show a trend",
    ):
        st.caption("Add a date or time column to compare performance over time.")

if category_column and category_summary is not None:
    category_data = (
        category_summary.rename("Value")
        .head(8)
        .sort_values(ascending=True)
        .rename_axis(category_column)
        .reset_index()
    )
    with category_chart_col.card(
        f"Top {category_column}",
        icon=":material/bar_chart:",
        caption=f"Ranked by total {measure}",
    ):
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis"},
                "dataset": {"source": category_data},
                "xAxis": {"type": "value", "name": measure},
                "yAxis": {"type": "category", "inverse": True},
                "series": [
                    {
                        "type": "bar",
                        "encode": {"x": "Value", "y": category_column},
                    }
                ],
            },
            alt=f"Top {category_column} values ranked by {measure}",
        )
else:
    with category_chart_col.card(
        "Category performance",
        icon=":material/bar_chart:",
        caption="A product or category column is needed",
    ):
        st.caption("Add a product, service, or category column to compare segments.")

if category_summary is not None and not category_summary.empty:
    leader = category_summary.index[0]
    leader_name = "Unspecified" if pd.isna(leader) else str(leader)
    leader_value = float(category_summary.iloc[0])
    with st.card(
        "What stands out",
        icon=":material/lightbulb:",
        caption="A descriptive result, not a profit or causal claim",
    ):
        metric_col, value_col = st.columns(2)
        metric_col.metric(f"Leading {category_column}", leader_name)
        value_col.metric(f"Recorded {measure}", format_total(leader_value))
        st.caption(
            f"Calculated by summing {measure} for each {category_column} "
            "in the selected dataset."
        )

st.subheader("Bring your own data", icon=":material/upload_file:")
with st.card(
    "Preview a sales CSV",
    icon=":material/preview:",
    caption="Nothing changes until you confirm the preview.",
):
    with st.form("sales_csv_preview_form", clear_on_submit=False):
        uploaded_file = st.file_uploader(
            "Sales CSV",
            type=["csv"],
            help="Use a CSV with a header row. The prototype keeps data in the current app session.",
        )
        preview_submitted = st.form_submit_button(
            "Preview CSV",
            type="primary",
            icon=":material/visibility:",
        )

    if preview_submitted:
        st.session_state.pop("pending_data", None)
        st.session_state.pop("pending_source", None)
        if uploaded_file is None:
            st.warning("Choose a CSV file before previewing it.")
        else:
            try:
                st.session_state["pending_data"] = read_csv_file(
                    uploaded_file.getvalue()
                )
                st.session_state["pending_source"] = uploaded_file.name
            except (
                UnicodeDecodeError,
                pd.errors.ParserError,
                pd.errors.EmptyDataError,
                ValueError,
            ) as error:
                st.error(f"Could not read {uploaded_file.name}: {error}")

    pending_data = st.session_state.get("pending_data")
    pending_source = st.session_state.get("pending_source")
    if pending_data is not None and pending_source is not None:
        pending_missing_count = int(pending_data.isna().sum().sum())
        st.caption(
            f"Reviewing **{pending_source}** · {len(pending_data):,} rows · "
            f"{len(pending_data.columns):,} columns · "
            f"{pending_missing_count:,} missing cells"
        )
        st.dataframe(
            pending_data.head(8),
            hide_index=True,
            alt="First eight rows in the CSV preview",
        )
        confirm_col, discard_col = st.columns(2, vertical_alignment="center")
        if confirm_col.button(
            "Use this dataset",
            type="primary",
            icon=":material/check:",
            key="confirm_csv_preview",
        ):
            st.session_state["active_data"] = pending_data
            st.session_state["active_source"] = pending_source
            st.session_state["dataset_revision"] = (
                st.session_state.get("dataset_revision", 0) + 1
            )
            st.session_state["dataset_notice"] = (
                f"{pending_source} is now selected for this app session."
            )
            st.session_state.pop("pending_data", None)
            st.session_state.pop("pending_source", None)
            st.rerun()
        if discard_col.button(
            "Discard preview",
            icon=":material/close:",
            key="discard_csv_preview",
        ):
            st.session_state.pop("pending_data", None)
            st.session_state.pop("pending_source", None)
            st.rerun()

    st.download_button(
        "Download sample CSV",
        data=SAMPLE_FILE.read_bytes(),
        file_name="sample_sales.csv",
        mime="text/csv",
        icon=":material/download:",
    )

with st.expander("View selected data", icon=":material/table:"):
    st.dataframe(
        data.head(20),
        hide_index=True,
        alt="First twenty rows in the selected dataset",
    )
