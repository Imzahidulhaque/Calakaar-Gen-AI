import streamlit as st


st.set_page_config(
    page_title="CALAKAAR Gen AI",
    page_icon=":material/insights:",
    layout="wide",
)

page = st.navigation(
    {
        "": [
            st.Page(
                "app_pages/dashboard.py",
                title="Command Centre",
                icon=":material/dashboard:",
                url_path="dashboard",
                default=True,
                help="See the current dataset, its key numbers, and the next useful action.",
            ),
        ],
        "Business brain": [
            st.Page(
                "app_pages/business_intelligence.py",
                title="Sales intelligence",
                icon=":material/analytics:",
                url_path="business-intelligence",
                help="Filter sales data and compare product, category, and region totals.",
            ),
            st.Page(
                "app_pages/generative_ai.py",
                title="Ask CALAKAAR",
                icon=":material/chat:",
                url_path="generative-ai",
                help="Explore a focused, evidence-linked answer from the current dataset.",
            ),
        ],
        "Growth": [
            st.Page(
                "app_pages/research_strategy.py",
                title="Research & strategy",
                icon=":material/search:",
                url_path="research-strategy",
                help="Review strategy prompts to validate against customer and market evidence.",
            ),
            st.Page(
                "app_pages/creative_intelligence.py",
                title="Growth studio",
                icon=":material/campaign:",
                url_path="creative-intelligence",
                help="Draft a campaign concept from your audience, goal, and selected channels.",
            ),
        ],
        "Operations": [
            st.Page(
                "app_pages/business_automation.py",
                title="Automations",
                icon=":material/smart_toy:",
                url_path="business-automation",
                help="Draft and export a workflow rule; this prototype does not execute it.",
            ),
        ],
    },
    position="sidebar",
)

with st.sidebar:
    st.title("CALAKAAR")
    st.caption("BUSINESS INTELLIGENCE")
    st.warning(
        "Prototype: do not upload sensitive customer or financial data.",
        icon=":material/lock:",
    )
    st.caption("Version 1.0 · Streamlit prototype")

st.title(page.title, icon=page.icon)
page.run()
