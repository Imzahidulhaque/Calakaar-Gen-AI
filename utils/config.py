import os

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError


def get_setting(name: str, default: str = "") -> str:
    environment_value = os.environ.get(name)
    if environment_value and environment_value.strip():
        return environment_value.strip()

    try:
        secret_value = st.secrets.get(name)
    except StreamlitSecretNotFoundError:
        return default

    if secret_value is None:
        return default
    return str(secret_value).strip() or default
