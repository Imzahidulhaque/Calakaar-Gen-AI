# CALAKAAR Gen AI

CALAKAAR is an early Streamlit prototype for exploring small-business sales data. The current pilot hypothesis is that retail and e-commerce owners need a reliable way to compare product or category performance.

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

## Tests

Run the focused data utility tests with Python's standard-library test runner:

```powershell
python -m unittest discover -s tests -v
```

## Prototype limitations

- The sample sales CSV is illustrative, not customer data.
- Ask CALAKAAR currently calculates a limited product/category comparison; it does not call an AI model.
- Data is held in the current Streamlit session. There is no authentication, tenant isolation, or durable storage.
- Do not upload sensitive customer or financial data.
