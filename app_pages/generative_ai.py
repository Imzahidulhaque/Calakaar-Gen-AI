import streamlit as st

from utils.data import get_active_data, preferred_category, preferred_measure


data, source_name = get_active_data()
measure = preferred_measure(data)
category = preferred_category(data)

if measure is None:
    st.warning("Add a CSV containing at least one numeric field.")
    st.stop()

goal = st.text_input("What outcome should this brief support?", "Increase revenue")
audience = st.text_input("Primary audience", "Business leaders")
tone = st.selectbox("Tone", ["Executive", "Analytical", "Action-oriented"])

total = float(data[measure].sum())
summary = (
    data.groupby(category, dropna=False)[measure].sum().sort_values(ascending=False)
    if category
    else None
)

if st.button("Generate brief", icon=":material/auto_awesome:", type="primary"):
    top = summary.index[0] if summary is not None and not summary.empty else "the leading segment"
    top_value = float(summary.iloc[0]) if summary is not None and not summary.empty else total
    st.subheader("Generated business brief")
    st.write(
        f"**Objective:** {goal}\n\n"
        f"**Audience:** {audience}\n\n"
        f"Using **{source_name}**, the data contains **{len(data):,} records** "
        f"and a total **{measure}** of **{top_value:,.2f}**. "
        f"The strongest {category or 'segment'} is **{top}**, with "
        f"**{top_value:,.2f}** in {measure}."
    )
    st.info(
        f"Recommended next step: prioritize the {top} opportunity, set a 30-day "
        f"baseline for {measure}, and review progress weekly."
    )
