import streamlit as st

from utils.data import get_active_data, preferred_category, preferred_measure


data, source_name = get_active_data()
measure = preferred_measure(data)
category = preferred_category(data)

st.caption("Create a first-draft campaign concept from your audience, goal, and channels.")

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
    if category and measure is not None:
        summary = data.groupby(category, dropna=False)[measure].sum().sort_values(ascending=False)
        if not summary.empty:
            top_segment = str(summary.index[0])

    with st.card(
        "Campaign concept",
        icon=":material/campaign:",
        caption="Draft template · review claims and brand fit before use",
    ):
        st.markdown("### Unlock measurable momentum")
        st.write(
            f"**Positioning:** Help {audience} achieve {goal.lower()} through "
            "clear, practical intelligence."
        )
        if top_segment:
            st.write(f"**Data-led angle:** Explore results relevant to {top_segment}.")
        st.write(
            "**Proof-led message:** Translate fragmented data into decisions "
            "your team can act on."
        )
        st.write(
            "**Channels:** "
            + (", ".join(channel) if channel else "LinkedIn, Email, Website")
        )
        st.caption(f"Dataset context: {source_name}")
