import pandas as pd
import streamlit as st

from components.ui import page_header
from services.gemini import (
    DEFAULT_GEMINI_MODEL,
    GeminiServiceError,
    MAX_STRATEGY_GROUPS,
    generate_strategy_brief,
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
    "Growth",
    "Research & strategy",
    "Explore dataset-backed hypotheses and validate them with customer and market evidence.",
    ":material/search:",
)

data, source_name = get_active_data()
measure = preferred_measure(data)
category = preferred_category(data)
gemini_api_key = get_setting("GEMINI_API_KEY")
gemini_model = get_setting("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)

st.badge("Dataset-based exploration", icon=":material/science:", color="blue")

if measure is None:
    st.warning("Add a CSV containing at least one numeric field.")
    st.stop()

summary = (
    data.groupby(category, dropna=False)[measure].sum().sort_values(ascending=False)
    if category
    else None
)
date_column = detect_date_column(data)
date_range = None
if date_column:
    dates = data[date_column].dropna()
    if not dates.empty:
        date_range = (
            f"{dates.min().date().isoformat()} to "
            f"{dates.max().date().isoformat()}"
        )

recorded_total = float(data[measure].sum())
safe_category_tokens = (
    "product",
    "category",
    "service",
    "region",
    "segment",
    "item",
    "sku",
)
personal_category_tokens = (
    "customer",
    "client",
    "account",
    "email",
    "phone",
    "address",
    "contact",
    "user",
)
category_name = str(category).lower() if category else ""
share_category = bool(
    category
    and any(token in category_name for token in safe_category_tokens)
    and not any(token in category_name for token in personal_category_tokens)
)
strategy_categories = []
if summary is not None and share_category:
    strategy_categories = [
        {
            "category": "Unspecified" if pd.isna(name) else str(name),
            "value": float(value),
        }
        for name, value in summary.head(MAX_STRATEGY_GROUPS).items()
    ]

strategy_evidence = {
    "measure": measure,
    "total": recorded_total,
    "row_count": len(data),
    "date_range": date_range,
    "category": category if share_category else None,
    "top_categories": strategy_categories,
}

st.caption(
    f"Source: {source_name} · {len(data):,} rows · "
    f"{measure}: {format_total(recorded_total)} in source units"
    + (f" · {date_range}" if date_range else "")
)
col1, col2 = st.columns(2)

with col1.card("Growth opportunities", icon=":material/trending_up:"):
    if summary is not None:
        leaders = (
            summary.head(3)
            .rename(f"Recorded {measure}")
            .rename_axis(category)
            .reset_index()
        )
        st.dataframe(
            leaders,
            hide_index=True,
            alt=f"Top three {category} values by recorded {measure}",
        )
        st.caption("A ranking to investigate, not a validated growth opportunity.")
    else:
        st.write("A product or category column is needed to compare segments.")

with col2.card(
    "Questions to validate",
    icon=":material/fact_check:",
    caption="Use customer and market evidence before making a decision",
):
    st.markdown(
        "- Does the leading segment also perform well on margin?\n"
        "- Are returns, discounts, and seasonality included?\n"
        "- Is the pattern consistent across regions and time periods?"
    )

with st.card(
    "Suggested validation steps",
    icon=":material/checklist:",
    caption="General guidance · not a researched or prioritized recommendation",
):
    st.write(
        "1. Validate the strongest segment with customer and market evidence.\n\n"
        "2. Define a 30-day pilot, owners, budget, and success threshold.\n\n"
        "3. Review leading indicators weekly and stop or scale based on results."
    )

question = st.text_area(
    "Strategy question",
    "Which product or category should we investigate to grow sales?",
    max_chars=300,
    key="strategy_question",
)

with st.card(
    "AI strategy brief",
    icon=":material/auto_awesome:",
    caption="Gemini uses the selected dataset summary only; no web search is performed",
):
    st.caption(
        "The brief separates recorded evidence from hypotheses. It is not "
        "market research, competitor analysis, or a validated recommendation."
    )
    if not gemini_api_key:
        st.info(
            "Gemini is not configured. Add GEMINI_API_KEY to "
            ".streamlit/secrets.toml or the deployment secrets."
        )
    else:
        with st.expander(
            "Review the data Gemini will receive",
            icon=":material/visibility:",
        ):
            st.write(f"**Question:** {question}")
            st.write(
                f"**Dataset summary:** {strategy_evidence['row_count']:,} rows · "
                f"{measure} total {format_total(recorded_total)} in source units"
                + (
                    f" · {date_range}"
                    if date_range
                    else " · no usable date range"
                )
            )
            if strategy_categories:
                st.dataframe(
                    pd.DataFrame(strategy_categories),
                    hide_index=True,
                    alt=(
                        f"Top {len(strategy_categories)} {category} totals "
                        f"sent to Gemini"
                    ),
                )
            else:
                st.caption(
                    "No category breakdown will be sent. Only the question and "
                    "numeric dataset summary are included."
                )
        st.caption(
            "Only the question and aggregates above are sent to Google after "
            "consent. Raw rows and the source filename are not sent. Do not "
            "include sensitive or confidential details."
        )
        consent = st.checkbox(
            "Send my question and these aggregate results to Google Gemini.",
            key="strategy_gemini_consent",
        )
        if st.button(
            "Generate strategy brief",
            icon=":material/auto_awesome:",
            disabled=not consent,
            key="generate_strategy_brief",
        ) and consent:
            st.session_state.pop("strategy_ai_result", None)
            try:
                with st.spinner("Generating a dataset-based strategy brief..."):
                    brief = generate_strategy_brief(
                        gemini_api_key,
                        question=question,
                        measure=measure,
                        total=recorded_total,
                        row_count=len(data),
                        date_range=date_range,
                        category=category if share_category else None,
                        top_categories=strategy_categories,
                        model=gemini_model,
                    )
            except GeminiServiceError as error:
                st.error(str(error))
            else:
                st.session_state["strategy_ai_result"] = {
                    "question": question,
                    "evidence": strategy_evidence,
                    "text": brief,
                }

    saved_strategy = st.session_state.get("strategy_ai_result")
    if saved_strategy is not None:
        if (
            saved_strategy["question"] == question
            and saved_strategy["evidence"] == strategy_evidence
        ):
            st.markdown(saved_strategy["text"])
            st.caption(
                "AI-generated hypotheses based only on the supplied aggregates. "
                "Verify important decisions against source data and external evidence."
            )
        else:
            st.info("The question or dataset changed. Generate a new brief to refresh it.")
