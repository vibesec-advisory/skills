# Contributing

Contributions should improve reliable agent behavior, not add generic AI advice.

Before opening a PR:

1. Explain the behavior failure the change addresses.
2. Add or update eval prompts.
3. Keep `description` trigger-first and starting with `Use when`.
4. Keep examples fictional or sanitized.
5. Run `python3 scripts/build_downloads.py` and `python3 evals/run_static_quality_checks.py`.
6. Update `docs/security-audit.md` if security posture changes.
