import streamlit as st

from utils.data import get_active_data, preferred_category, preferred_measure


data, source_name = get_active_data()
measure = preferred_measure(data)
category = preferred_category(data)

st.caption(
    "Strategy prompts are starting points to validate with customer and market evidence."
)
st.badge("Exploratory preview", icon=":material/science:", color="blue")

if measure is None:
    st.warning("Add a CSV containing at least one numeric field.")
    st.stop()

summary = (
    data.groupby(category, dropna=False)[measure].sum().sort_values(ascending=False)
    if category
    else None
)

st.caption(f"Source: {source_name}")
col1, col2 = st.columns(2)

with col1.card("Growth opportunities", icon=":material/trending_up:"):
    if summary is not None:
        for name in summary.head(3).index:
            st.checkbox(f"Explore {name}", key=f"opportunity_{name}")
    else:
        st.write("Upload category data to identify opportunities.")

with col2.card("Risk watchlist", icon=":material/error:"):
    st.checkbox("Review low-volume segments", key="risk_volume")
    st.checkbox("Review data completeness", key="risk_data")
    st.checkbox("Review category concentration", key="risk_concentration")

with st.card("Prioritized action plan", icon=":material/checklist:"):
    st.write(
        "1. Validate the strongest segment with customer and market evidence.\n\n"
        "2. Define a 30-day pilot, owners, budget, and success threshold.\n\n"
        "3. Review leading indicators weekly and stop or scale based on results."
    )
