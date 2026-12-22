import streamlit as st


st.set_page_config(
    page_title="CALAKAAR Gen AI",
    page_icon=":material/insights:",
    layout="wide",
)

page = st.navigation(
    [
        st.Page(
            "app_pages/dashboard.py",
            title="Dashboard",
            icon=":material/dashboard:",
            url_path="dashboard",
            default=True,
            help="Upload data and review KPIs, trends, and category performance.",
        ),
        st.Page(
            "app_pages/business_intelligence.py",
            title="Business Intelligence",
            icon=":material/analytics:",
            url_path="business-intelligence",
            help="Filter and compare business data across time and categories.",
        ),
        st.Page(
            "app_pages/generative_ai.py",
            title="Generative AI",
            icon=":material/auto_awesome:",
            url_path="generative-ai",
            help="Turn the loaded dataset into a concise AI-generated business brief.",
        ),
        st.Page(
            "app_pages/research_strategy.py",
            title="Research & Strategy",
            icon=":material/search:",
            url_path="research-strategy",
            help="Explore opportunities, risks, and prioritized strategic actions.",
        ),
        st.Page(
            "app_pages/creative_intelligence.py",
            title="Creative Intelligence",
            icon=":material/palette:",
            url_path="creative-intelligence",
            help="Generate campaign angles, audience messages, and channel plans.",
        ),
        st.Page(
            "app_pages/business_automation.py",
            title="Business Automation",
            icon=":material/smart_toy:",
            url_path="business-automation",
            help="Create and export repeatable automation rules for business operations.",
        ),
    ],
    position="sidebar",
)

st.sidebar.title("CALAKAAR")
st.sidebar.caption("Gen AI | Version 1.0")
st.title(page.title, icon=page.icon)
page.run()
