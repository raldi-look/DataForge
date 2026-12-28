# DataForge — Data Analytics & Engineering

An ETL pipeline for CSV or Excel data: ingestion, quality profiling, duplicate removal, missing-value handling, numeric anomaly indicators and SQLite export. Produces a cleaned dataset and structured quality report.

## Getting started

Requires Python 3.10+.

```bash
python -m venv .venv
# Activate the virtual environment before installing dependencies.
python -m pip install -r requirements.txt
python dataforge.py examples/sales.csv --out artifacts
```

## Verification

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

## Scope

Anomaly flags use a simple z-score threshold. Review data types and imputation choices before using transformed data in production.
