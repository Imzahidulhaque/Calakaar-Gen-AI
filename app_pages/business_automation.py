import json
from datetime import date

import streamlit as st

from components.ui import page_header
from services.gemini import (
    DEFAULT_GEMINI_MODEL,
    GeminiServiceError,
    WORKFLOW_ACTIONS,
    WORKFLOW_TRIGGERS,
    generate_workflow_design,
)
from utils.config import get_setting
from utils.data import get_active_data


page_header(
    "Operations",
    "Business Automation",
    "Draft a repeatable workflow rule and export it for review.",
    ":material/smart_toy:",
)

data, source_name = get_active_data()
gemini_api_key = get_setting("GEMINI_API_KEY")
gemini_model = get_setting("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)

st.warning(
    "Draft only: workflows are not scheduled, messages are not sent, and "
    "business records are not changed.",
    title="Workflows remain inactive",
)

workflow_name = st.text_input(
    "Workflow name",
    "Weekly sales review",
    max_chars=100,
    key="workflow_name",
)
trigger = st.selectbox(
    "Trigger",
    WORKFLOW_TRIGGERS,
    key="workflow_trigger",
)
action = st.selectbox(
    "Action",
    WORKFLOW_ACTIONS,
    key="workflow_action",
)
owner = st.text_input(
    "Owner",
    "Business operations",
    max_chars=100,
    key="workflow_owner",
)

threshold = None
if trigger == "Metric threshold reached":
    threshold = st.number_input(
        "Threshold",
        min_value=0.0,
        value=1000.0,
        key="workflow_threshold",
    )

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

with st.card(
    "AI workflow design",
    icon=":material/auto_awesome:",
    caption="Optional · planning only, not an executable automation",
):
    st.caption(
        f"Model: {gemini_model}. Workflow name, owner, dataset, and source "
        "filename are not sent to Gemini."
    )
    if not gemini_api_key:
        st.info(
            "Gemini is not configured. Add GEMINI_API_KEY to "
            ".streamlit/secrets.toml or the deployment secrets."
        )
    else:
        consent = st.checkbox(
            "Send only the trigger, action, and threshold to Google Gemini "
            "to draft a workflow design.",
            key="workflow_gemini_consent",
        )
        if st.button(
            "Draft workflow design",
            icon=":material/auto_awesome:",
            disabled=not consent,
            key="generate_workflow_design",
        ) and consent:
            st.session_state.pop("workflow_ai_result", None)
            try:
                with st.spinner("Drafting a workflow design..."):
                    design = generate_workflow_design(
                        gemini_api_key,
                        trigger=trigger,
                        action=action,
                        threshold=threshold,
                        model=gemini_model,
                    )
            except GeminiServiceError as error:
                st.error(str(error))
            else:
                st.session_state["workflow_ai_result"] = {
                    "trigger": trigger,
                    "action": action,
                    "threshold": threshold,
                    "text": design,
                }

    saved_design = st.session_state.get("workflow_ai_result")
    if saved_design is not None:
        if (
            saved_design["trigger"] == trigger
            and saved_design["action"] == action
            and saved_design["threshold"] == threshold
        ):
            st.markdown(saved_design["text"])
            st.caption(
                "Draft only. Review dependencies and safeguards; this design "
                "does not run, send messages, or change records."
            )
        else:
            st.info("Workflow inputs changed. Draft a new design to refresh it.")
