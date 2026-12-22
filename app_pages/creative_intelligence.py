import streamlit as st

from utils.data import get_active_data, preferred_category, preferred_measure


data, source_name = get_active_data()
measure = preferred_measure(data)
category = preferred_category(data)

brand = st.text_input("Brand or product", "CALAKAAR")
audience = st.text_input("Audience", "Growing businesses")
goal = st.selectbox(
    "Campaign goal",
    ["Generate demand", "Launch a product", "Build trust", "Retain customers"],
)
channel = st.pills(
    "Channels",
    ["LinkedIn", "Email", "Website", "Social"],
    selection_mode="multi",
)

if st.button("Create campaign brief", icon=":material/palette:", type="primary"):
    top_segment = ""
    if category:
        summary = data.groupby(category, dropna=False)[measure].sum().sort_values(ascending=False)
        if not summary.empty:
            top_segment = str(summary.index[0])

    st.subheader("Campaign concept")
    st.write(f"**Name:** Unlock measurable momentum")
    st.write(
        f"**Positioning:** Help {audience} achieve {goal.lower()} through "
        f"clear, practical intelligence."
    )
    if top_segment:
        st.write(f"**Data-led angle:** Lead with results relevant to {top_segment}.")
    st.write(
        "**Proof-led message:** Translate fragmented data into decisions your "
        "team can act on."
    )
    st.write(
        "**Channels:** "
        + (", ".join(channel) if channel else "LinkedIn, Email, Website")
    )
    st.caption(f"Based on {source_name}")
