import json
from datetime import date

import streamlit as st

from utils.data import get_active_data


data, source_name = get_active_data()

st.caption("Draft a repeatable rule and export it for review.")
st.warning(
    "Draft only: this prototype does not schedule workflows, send messages, or "
    "change business records.",
    title="No actions will be executed",
)

workflow_name = st.text_input("Workflow name", "Weekly sales review")
trigger = st.selectbox(
    "Trigger",
    ["Every week", "New data uploaded", "Metric threshold reached"],
)
action = st.selectbox(
    "Action",
    ["Generate a summary", "Notify the team", "Create an action report"],
)
owner = st.text_input("Owner", "Business operations")

threshold = None
if trigger == "Metric threshold reached":
    threshold = st.number_input("Threshold", min_value=0.0, value=1000.0)

rule = {
    "workflow": workflow_name,
    "trigger": trigger,
    "action": action,
    "owner": owner,
    "threshold": threshold,
    "source": source_name,
    "rows": len(data),
    "created": date.today().isoformat(),
}

with st.card("Automation preview", icon=":material/smart_toy:"):
    st.json(rule)

st.download_button(
    "Download automation rule",
    data=json.dumps(rule, indent=2),
    file_name="calakaar-automation.json",
    mime="application/json",
)
