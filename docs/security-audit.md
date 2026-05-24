# Security Audit Status

Status: **local scaffold, not published**

## Local checks

- Static quality checks: pending until `python3 evals/run_static_quality_checks.py` is run after edits.
- Download build: pending until `python3 scripts/build_downloads.py` is run after edits.
- Secret scan: covered by local static checker regexes.

## External checks

- Gen Agent Trust Hub: not submitted yet.
- Socket: not submitted yet.
- Snyk: not submitted yet.

## Publication rule

Do not publish, promote, or add website hero copy until all external checks return Pass or Low Risk.
