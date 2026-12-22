import streamlit as st

from components.ui import page_header
from utils.data import get_active_data
from utils.reporting import build_business_report


page_header(
    "Workspace",
    "Reports",
    "Generate a downloadable summary from the currently selected dataset.",
    ":material/description:",
)

data, source_name = get_active_data()
report = build_business_report(data, source_name)

st.caption(
    f"Source: {source_name} · {len(data):,} rows · "
    "Generated from the current app session."
)
st.text_area("Report preview", value=report, height=420, disabled=True)
st.download_button(
    "Download report",
    data=report,
    file_name="calakaar-business-report.md",
    mime="text/markdown",
    icon=":material/download:",
    type="primary",
)
st.caption("Reports are downloaded to your device and are not saved in the app.")
