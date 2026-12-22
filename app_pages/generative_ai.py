import pandas as pd
import streamlit as st

from components.ui import page_header
from services.gemini import (
    DEFAULT_GEMINI_MODEL,
    GeminiServiceError,
    explain_calculation,
)
from utils.config import get_setting
from utils.data import (
    detect_date_column,
    format_total,
    get_active_data,
    preferred_category,
    preferred_measure,
)


page_header(
    "Central intelligence",
    "Ask CALAKAAR",
    "Get a focused, evidence-linked comparison from the selected dataset.",
    ":material/chat:",
)

data, source_name = get_active_data()
numeric_columns = data.select_dtypes(include="number").columns.tolist()
category = preferred_category(data)
date_column = detect_date_column(data)
gemini_api_key = get_setting("GEMINI_API_KEY")
gemini_model = get_setting("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)

st.caption(
    "CALAKAAR calculates the result from your data. You can optionally ask "
    "Gemini to explain that verified result."
)
st.markdown("Compare product or category contributions to a numeric measure.")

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
        max_chars=300,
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
    st.session_state.pop("gemini_explanation", None)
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
            period = None
            if date_column:
                date_values = data[date_column].dropna()
                if not date_values.empty:
                    period = (
                        f"{date_values.min().date().isoformat()} to "
                        f"{date_values.max().date().isoformat()}"
                    )
            st.session_state["ask_result"] = {
                "question": question,
                "category": category,
                "measure": measure,
                "source": source_name,
                "row_count": len(data),
                "period": period,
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
            caption=(
                f"Based on {result['source']} · {result['row_count']:,} rows"
                + (f" · {result['period']}" if result["period"] else "")
            ),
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

        with st.expander(
            "AI explanation (optional)",
            icon=":material/auto_awesome:",
        ):
            st.caption(
                f"Google Gemini · {gemini_model}. The question and aggregated "
                "category totals are sent to Google only when you request an "
                "explanation; raw CSV rows are not sent."
            )
            if not gemini_api_key:
                st.info(
                    "Gemini is not configured. Add GEMINI_API_KEY to "
                    ".streamlit/secrets.toml or the deployment secrets."
                )
            else:
                consent = st.checkbox(
                    "Send my question and these aggregate results to Google "
                    "Gemini for an explanation.",
                    key="gemini_explanation_consent",
                )
                if st.button(
                    "Explain with Gemini",
                    icon=":material/auto_awesome:",
                    disabled=not consent,
                    key="generate_gemini_explanation",
                ):
                    ranked_categories = [
                        {
                            "category": (
                                "Unspecified"
                                if pd.isna(row[result["category"]])
                                else str(row[result["category"]])
                            ),
                            "value": float(row["Recorded value"]),
                        }
                        for _, row in result["ranked"].iterrows()
                    ]
                    calculation = {
                        "measure": result["measure"],
                        "category": result["category"],
                        "leading_category": result["leader"],
                        "leading_value": result["leader_value"],
                        "total": result["total"],
                        "row_count": result["row_count"],
                        "date_range": result["period"],
                        "top_categories": ranked_categories,
                    }
                    try:
                        with st.spinner("Asking Gemini to explain the result..."):
                            explanation = explain_calculation(
                                gemini_api_key,
                                result["question"],
                                calculation,
                                model=gemini_model,
                            )
                    except GeminiServiceError as error:
                        st.session_state.pop("gemini_explanation", None)
                        st.error(str(error))
                    else:
                        st.session_state["gemini_explanation"] = {
                            "text": explanation,
                            "revision": result["revision"],
                            "measure": result["measure"],
                            "question": result["question"],
                        }

                explanation = st.session_state.get("gemini_explanation")
                if (
                    explanation is not None
                    and explanation["revision"] == result["revision"]
                    and explanation["measure"] == result["measure"]
                    and explanation["question"] == result["question"]
                ):
                    st.markdown(explanation["text"])
                    st.caption(
                        "AI-generated explanation of the calculation above. "
                        "Verify important decisions against your source data."
                    )
