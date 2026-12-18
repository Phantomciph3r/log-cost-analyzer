# Log & Cost Analyzer

A Python tool that reads a server log and a billing CSV, then prints reports.

## What it does
- Counts error and WARNING lines for each service.
- Skips and counts malformed log lines
- Totals the cost and budget for each team and flags teams over budget
- Prints tables with tabulate
- Writes report.json and report.csv

## Setup
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

## Run
python main.py app.log billing.csv

If a file is missing, it prints "File not found" and exits with status 1.