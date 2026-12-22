import pandas as pd
import streamlit as st

from utils.data import format_total, get_active_data, preferred_category, preferred_measure


data, source_name = get_active_data()
numeric_columns = data.select_dtypes(include="number").columns.tolist()
category = preferred_category(data)

st.caption(
    "A focused answer from the selected data. This prototype uses deterministic "
    "calculations and does not call an AI model."
)
st.markdown("Ask which products or categories contribute most to a numeric measure.")

if not numeric_columns:
    st.warning(
        "Upload a CSV with a numeric sales, revenue, or units column to continue.",
        title="No numeric measure found",
    )
    st.stop()

preferred = preferred_measure(data)
measure = st.selectbox(
    "Measure to compare",
    numeric_columns,
    index=numeric_columns.index(preferred) if preferred in numeric_columns else 0,
)

with st.form("ask_calakaar_form", border=False):
    question = st.text_input(
        "Ask a question",
        value="Which products or categories contribute most?",
        key="ask_question",
        help="For now, Ask CALAKAAR answers product/category contribution questions.",
    )
    submitted = st.form_submit_button(
        "Analyze this data",
        type="primary",
        icon=":material/search:",
    )

if submitted:
    st.session_state.pop("ask_result", None)
    st.session_state.pop("ask_error", None)
    product_question = any(
        term in question.lower()
        for term in ("product", "category", "categories", "item", "sku")
    )
    if not product_question:
        st.session_state["ask_error"] = (
            "This prototype currently answers questions about contribution by "
            "product or category. Try: “Which products contribute most?”"
        )
    elif category is None or not any(
        term in str(category).lower()
        for term in ("product", "category", "service", "item", "sku")
    ):
        st.session_state["ask_error"] = (
            "No product or category column was identified. Add a clearly named "
            "product or category field to the CSV."
        )
    else:
        grouped = (
            data.groupby(category, dropna=False)[measure]
            .sum()
            .sort_values(ascending=False)
        )
        total = float(data[measure].sum())
        if grouped.empty:
            st.session_state["ask_error"] = (
                "There are no product/category values to compare."
            )
        else:
            leader = grouped.index[0]
            leader_name = "Unspecified" if pd.isna(leader) else str(leader)
            leader_value = float(grouped.iloc[0])
            st.session_state["ask_result"] = {
                "question": question,
                "category": category,
                "measure": measure,
                "source": source_name,
                "revision": st.session_state.get("dataset_revision", 0),
                "leader": leader_name,
                "leader_value": leader_value,
                "total": total,
                "ranked": grouped.head(5)
                .rename("Recorded value")
                .rename_axis(category)
                .reset_index(),
            }

ask_error = st.session_state.get("ask_error")
if ask_error:
    st.warning(ask_error)

result = st.session_state.get("ask_result")
if result is not None:
    current_revision = st.session_state.get("dataset_revision", 0)
    if result["revision"] != current_revision or result["measure"] != measure:
        st.info("The dataset or measure changed. Analyze the question again.")
    else:
        with st.card(
            "Calculated answer",
            icon=":material/insights:",
            caption=f"Based on {result['source']}",
        ):
            st.caption(f"Question: {result['question']}")
            st.markdown(
                f"**{result['leader']}** is the leading {result['category']} by "
                f"recorded **{result['measure']}** in this dataset."
            )
            result_col, total_col = st.columns(2)
            result_col.metric(
                f"Leading {result['category']}",
                result["leader"],
                border=True,
            )
            total_col.metric(
                f"{result['measure']} for this group",
                format_total(result["leader_value"]),
                border=True,
            )
            if result["total"] > 0:
                st.caption(
                    f"This group represents "
                    f"{result['leader_value'] / result['total']:.1%} of the "
                    f"recorded {result['measure']} total "
                    f"({format_total(result['total'])})."
                )

        st.dataframe(
            result["ranked"],
            hide_index=True,
            alt=f"Top five {result['category']} values by {result['measure']}",
        )
        with st.expander("How this was calculated", icon=":material/functions:"):
            st.write(
                f"The app summed **{result['measure']}** for each "
                f"**{result['category']}**, then ranked the groups from highest "
                "to lowest."
            )
            st.caption(
                f"Source: {result['source']} · {len(data):,} rows · values shown "
                "in source units. Currency is not inferred, and this result "
                "does not establish profit or explain causation."
            )
