# Lakehouse Quality Monitor

Python monitoring project for checking lakehouse datasets, surfacing quality regressions, and summarizing operational health.

## Why This Exists

Framed like a data-platform guardrail service that helps teams spot silent regressions before dashboards and models drift.

## What This Demonstrates

- health checks around data completeness and stability
- quality summaries that read like operational reports
- repeatable validation logic instead of ad hoc scripts

## Architecture

1. dataset observations are loaded into quality checks
1. rules classify failures, warnings, and healthy signals
1. summary outputs package the results for downstream monitoring

## Run It

```bash
python -m unittest
```

## Verification

Use `python -m unittest` to validate monitoring and classification behavior.
