from datetime import date

import pandas as pd

from utils.data import (
    detect_date_column,
    format_total,
    preferred_category,
    preferred_measure,
)


def _markdown_cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def build_business_report(
    data: pd.DataFrame,
    source_name: str,
    generated_on: date | None = None,
) -> str:
    report_data = data.copy()
    generated_on = generated_on or date.today()
    date_column = detect_date_column(report_data)
    measure = preferred_measure(report_data)
    category = preferred_category(report_data)

    lines = [
        "# CALAKAAR Business Intelligence Report",
        "",
        f"- Source: {_markdown_cell(source_name)}",
        f"- Generated: {generated_on.isoformat()}",
        f"- Rows analyzed: {len(report_data):,}",
        f"- Columns: {len(report_data.columns):,}",
        f"- Missing cells: {int(report_data.isna().sum().sum()):,}",
        "- Values use the source's units; currency is not inferred.",
    ]

    if date_column:
        date_values = report_data[date_column].dropna()
        if not date_values.empty:
            lines.append(
                f"- Date range: {date_values.min().date().isoformat()} to "
                f"{date_values.max().date().isoformat()}"
            )

    if measure is None:
        lines.extend(
            [
                "",
                "## Numeric summary",
                "",
                "No numeric measure was detected, so totals and category rankings "
                "are unavailable.",
            ]
        )
        return "\n".join(lines)

    total = float(report_data[measure].sum())
    lines.extend(
        [
            "",
            "## Numeric summary",
            "",
            f"- Primary measure: {_markdown_cell(measure)}",
            f"- Total recorded value: {format_total(total)}",
        ]
    )

    if category is None:
        lines.extend(
            [
                "",
                "No category field was detected, so a category ranking is "
                "unavailable.",
            ]
        )
        return "\n".join(lines)

    grouped = (
        report_data.groupby(category, dropna=False)[measure]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    lines.extend(
        [
            "",
            "## Top categories",
            "",
            f"Ranked by recorded {_markdown_cell(measure)}:",
            "",
            f"| {_markdown_cell(category)} | Recorded value |",
            "| --- | ---: |",
        ]
    )
    for label, value in grouped.items():
        display_label = "Unspecified" if pd.isna(label) else _markdown_cell(label)
        lines.append(f"| {display_label} | {format_total(float(value))} |")

    lines.extend(
        [
            "",
            "These are descriptive totals only. They do not establish profit, "
            "causation, or future performance.",
        ]
    )
    return "\n".join(lines)
