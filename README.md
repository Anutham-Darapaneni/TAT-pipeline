# TAT ETL Pipeline

A small data pipeline built around a turnaround-time (TAT) problem.
It uses made-up sample data only.

## What it does

- Extract: reads lot records from a CSV and owner data from a REST API
  (with retries and timeouts)
- Transform: parses mixed date formats, removes duplicates, calculates
  TAT in days, and sets aside invalid rows with a reason
- Check: looks for duplicates, blank keys, impossible values, and
  confirms that every input row is accounted for
- Load: writes clean and rejected rows to SQLite (safe to re-run)
- Test: pytest unit tests for the transform logic

## Setup

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Run

    python make_sample_data.py
    python pipeline.py
    python -m pytest -v

## Design notes

- Raw data is never modified, and outputs can be rebuilt at any time
- Every run is logged to pipeline.log, and a failed check stops the run
- The load step replaces its tables, so re-running creates no duplicates

## Next steps

- Incremental loads with unique keys and upserts
- Scheduling and failure alerts
- A read-only MCP server so AI tools can query the results