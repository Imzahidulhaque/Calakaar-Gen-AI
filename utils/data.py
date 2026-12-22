import csv
from io import BytesIO, StringIO
from pathlib import Path

import pandas as pd
import streamlit as st


SAMPLE_FILE = Path(__file__).resolve().parents[1] / "sample_sales.csv"


def read_csv_file(contents: bytes) -> pd.DataFrame:
    data = pd.read_csv(BytesIO(contents))
    if data.empty:
        raise ValueError("The CSV has headers but no data rows.")

    header = next(
        (row for row in csv.reader(StringIO(contents.decode("utf-8-sig"))) if row),
        [],
    )
    if len(data.columns) != len(header):
        raise ValueError("The CSV header could not be interpreted consistently.")

    columns = [column.strip() for column in header]
    if any(not column for column in columns):
        raise ValueError("Every column must have a name.")
    if len(set(columns)) != len(columns):
        raise ValueError("Column names must be unique.")

    data.columns = columns
    return data


@st.cache_data
def load_sample_data() -> pd.DataFrame:
    return read_csv_file(SAMPLE_FILE.read_bytes())


def get_active_data() -> tuple[pd.DataFrame, str]:
    data = st.session_state.get("active_data")
    source_name = st.session_state.get("active_source", "Sample sales data")
    if data is None:
        data = load_sample_data().copy()
    return data, source_name


def detect_date_column(data: pd.DataFrame) -> str | None:
    candidates = [
        column
        for column in data.columns
        if any(token in str(column).lower() for token in ("date", "time"))
    ]
    for column in candidates:
        parsed = pd.to_datetime(data[column], errors="coerce")
        non_empty = data[column].notna()
        if non_empty.any() and parsed[non_empty].notna().mean() >= 0.8:
            data[column] = parsed
            return column
    return None


def preferred_measure(data: pd.DataFrame) -> str | None:
    numeric_columns = data.select_dtypes(include="number").columns.tolist()
    if not numeric_columns:
        return None
    for keyword in ("revenue", "sales", "amount", "profit"):
        match = next(
            (column for column in numeric_columns if keyword in str(column).lower()),
            None,
        )
        if match:
            return match
    return numeric_columns[0]


def preferred_category(data: pd.DataFrame) -> str | None:
    candidates = data.select_dtypes(
        include=["object", "category", "string"]
    ).columns.tolist()
    for keyword in ("product", "category", "service", "region", "segment"):
        match = next(
            (column for column in candidates if keyword in str(column).lower()),
            None,
        )
        if match:
            return match
    return candidates[0] if candidates else None


def format_total(value: float) -> str:
    return f"{value:,.2f}".removesuffix(".00")
