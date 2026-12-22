# CALAKAAR Gen AI

CALAKAAR is an early Streamlit prototype for exploring small-business sales data. The current pilot hypothesis is that retail and e-commerce owners need a reliable way to compare product or category performance.

## Current capabilities

- A branded, grouped sidebar and shared page headers, using the existing Streamlit theme configuration.
- Dashboard summaries, CSV preview and confirmation, and basic sales/category analysis.
- A downloadable Markdown report generated from the current session's dataset; report history is not persisted.
- Ask CALAKAAR calculates a limited product/category comparison from the selected data. With Gemini configured, it can optionally explain those aggregates; raw CSV rows are not sent to Gemini.
- Research & strategy offers exploratory guidance and can optionally create a dataset-only Gemini brief. Creative Intelligence creates a template draft and can optionally generate a campaign brief with Gemini. Business Automation previews and exports a rule, with an optional Gemini-generated workflow design.

## Requirements

- Python 3.13
- The pinned packages in `requirements.txt`

## Setup and run on Windows

From the project directory, create and activate a virtual environment, install dependencies, and start the app:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

## Optional Gemini features

The app's deterministic analysis and template campaign draft work without an API key. To enable Gemini features locally, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and replace the placeholder `GEMINI_API_KEY`. The example model is `gemini-helium`; set `GEMINI_MODEL` in the same file to change it. The real secrets file is ignored by Git.

For Streamlit Community Cloud, add `GEMINI_API_KEY` and optionally `GEMINI_MODEL` in the app's **Settings → Secrets**. Each Gemini action requires separate consent. The analysis explanation sends the question and aggregate calculation values; campaign generation sends only the brand or product, audience, goal, and selected channels; strategy generation sends the question, row count, date range, measure total, and up to three category totals for recognized non-customer grouping columns; workflow design sends only the selected trigger, action, and threshold. Workflow name, owner, dataset, and source filename are not sent to Gemini. No Gemini feature sends raw dataset rows, and API-side interaction storage is disabled. Research & strategy does not perform web or competitor research. Business Automation only drafts a design; it does not schedule workflows, send messages, or change records. Do not enter sensitive or confidential details. Gemini API usage may incur charges.

## Tests

Run the tests with Python's standard-library test runner:

```powershell
python -m unittest discover -s tests -v
```

## Prototype limitations

- The sample sales CSV is illustrative, not customer data.
- Ask CALAKAAR currently calculates a limited product/category comparison before optionally asking Gemini to explain it.
- Data is held in the current Streamlit session. There is no authentication, tenant isolation, or durable storage.
- Do not upload sensitive customer or financial data.
