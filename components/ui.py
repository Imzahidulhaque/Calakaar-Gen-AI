from pathlib import Path

import streamlit as st


STYLESHEET = Path(__file__).resolve().parents[1] / "assets" / "styles.css"


def load_styles() -> None:
    css = STYLESHEET.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def page_header(
    eyebrow: str,
    title: str,
    description: str,
    icon: str,
) -> None:
    st.caption(eyebrow.upper())
    st.title(title, icon=icon)
    st.markdown(description)
    st.divider()
