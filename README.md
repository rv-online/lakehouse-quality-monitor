# Lakehouse Quality Monitor

Python analytics project for dataset quality scoring. It packages a small but reviewable workflow with deterministic scoring, JSON outputs, and unit tests.

## What It Shows

- freshness, completeness, and ownership-driven data reliability
- clear ingestion and summarization logic
- CLI entrypoint and test coverage

## Run

```bash
python -m src.analyzer --input data/datasets.ndjson --output out/report.json
```

## Test

```bash
python -m unittest discover -s tests
```
