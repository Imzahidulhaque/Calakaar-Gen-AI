import streamlit as st

from components.ui import load_styles

st.set_page_config(
    page_title="CALAKAAR Gen AI",
    page_icon=":material/insights:",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        "About": "CALAKAAR Gen AI — Generative Intelligence for Business.",
    },
)

page = st.navigation(
    {
        "OVERVIEW": [
            st.Page(
                "app_pages/dashboard.py",
                title="Home",
                icon=":material/dashboard:",
                url_path="dashboard",
                default=True,
                help="Review the selected dataset and open an analysis.",
            ),
            st.Page(
                "app_pages/reports.py",
                title="Reports",
                icon=":material/description:",
                url_path="reports",
                help="Generate and download a report from the selected dataset.",
            ),
        ],
        "BUSINESS INTELLIGENCE": [
            st.Page(
                "app_pages/business_intelligence.py",
                title="Business Intelligence",
                icon=":material/analytics:",
                url_path="business-intelligence",
                help="Filter the current dataset and compare recorded totals.",
            ),
            st.Page(
                "app_pages/generative_ai.py",
                title="Central AI Intelligence",
                icon=":material/chat:",
                url_path="generative-ai",
                help="Ask a supported question about the current dataset.",
            ),
        ],
        "GROWTH": [
            st.Page(
                "app_pages/research_strategy.py",
                title="Research & strategy",
                icon=":material/search:",
                url_path="research-strategy",
                help="Review strategy prompts to validate against customer and market evidence.",
            ),
            st.Page(
                "app_pages/creative_intelligence.py",
                title="Creative Intelligence",
                icon=":material/campaign:",
                url_path="creative-intelligence",
                help="Create a first-draft campaign concept.",
            ),
        ],
        "OPERATIONS": [
            st.Page(
                "app_pages/business_automation.py",
                title="Business Automation",
                icon=":material/smart_toy:",
                url_path="business-automation",
                help="Draft and export a workflow rule for review.",
            ),
        ],
    },
    position="hidden",
)

load_styles()

with st.sidebar:
    st.markdown("## CALAKAAR")
    st.caption("GENERATIVE INTELLIGENCE FOR BUSINESS")
    st.divider()
    st.caption("WORKSPACE")
    st.page_link(
        "app_pages/dashboard.py",
        label="Home",
        icon=":material/dashboard:",
        width="stretch",
    )
    st.page_link(
        "app_pages/reports.py",
        label="Reports",
        icon=":material/description:",
        width="stretch",
    )
    st.caption("INTELLIGENCE")
    st.page_link(
        "app_pages/business_intelligence.py",
        label="Business Intelligence",
        icon=":material/analytics:",
        width="stretch",
    )
    st.page_link(
        "app_pages/generative_ai.py",
        label="Central AI Intelligence",
        icon=":material/chat:",
        width="stretch",
    )
    st.caption("GROWTH")
    st.page_link(
        "app_pages/research_strategy.py",
        label="Research & strategy",
        icon=":material/search:",
        width="stretch",
    )
    st.page_link(
        "app_pages/creative_intelligence.py",
        label="Creative Intelligence",
        icon=":material/campaign:",
        width="stretch",
    )
    st.caption("OPERATIONS")
    st.page_link(
        "app_pages/business_automation.py",
        label="Business Automation",
        icon=":material/smart_toy:",
        width="stretch",
    )
    st.divider()
    st.caption("CURRENT DATASET")
    st.caption(st.session_state.get("active_source", "Sample sales data"))
    st.divider()
    st.warning(
        "Prototype build. Do not upload sensitive customer or financial data.",
        icon=":material/lock:",
    )
    st.caption("Version 1.0 · Streamlit")

page.run()
