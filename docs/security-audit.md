# Security Audit Status

Status: **public repository created, not yet externally certified or promoted**

Last updated: 2026-05-24T09:45:23Z

Repository: https://github.com/vibesec-advisory/skills

## Local checks

| Check | Result | Evidence |
|---|---:|---|
| Download build | Pass | `python3 scripts/build_downloads.py` built 8 individual ZIPs plus `dist/ai-governance-skills.zip`. |
| Static quality checks | Pass | `python3 evals/run_static_quality_checks.py` returned `PASS`, `skills=8`, `eval_cases=64`. |
| ZIP integrity | Pass | All 9 ZIP files returned `testzip=ok`. |
| Local skills discovery | Pass | `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx --yes skills add /home/hunter/vibesec-advisory-skills --list` found 8 skills. |
| Remote skills discovery | Pass | `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx --yes skills add vibesec-advisory/skills --list` cloned the GitHub repo and found 8 skills. |
| GitHub Actions quality workflow | Pass | `quality` workflow run `26357480649` completed successfully on `main`. |
| Gitleaks secret scan | Pass | `gitleaks detect --source . --no-git --redact` found no leaks. |
| TruffleHog filesystem scan | Pass | `trufflehog filesystem --no-update . --json` found 0 verified and 0 unverified secrets. |

## External checks

| Provider | Result | Notes |
|---|---:|---|
| Gen Agent Trust Hub | Blocked / pending | Public Skill Scanner API at `https://ai.gendigital.com/api/scan/lookup` returned `400 {"error":"Invalid skill URL"}` for GitHub and skills.sh URLs. Current public endpoint appears limited to ClawHub/OpenClaw skill URLs, so this repo still needs Gen/skills.sh-side audit when supported or after marketplace indexing. |
| Socket | Blocked / pending | `npx --yes socket scan create --read-only --json ...` requires Socket org configuration and an API token. No Socket API token is configured in this environment. skills.sh/Socket integration may also scan during marketplace indexing, but no pass result is visible yet. |
| Snyk | Blocked / pending | `npx --yes snyk code test` reached Snyk CLI `1.1305.0` but failed with `SNYK-0005` / `401 Unauthorized`. No Snyk token is configured in this environment. |

## Publication rule

The repository may be shared as a public draft/installable skill pack, but do not promote it as audited, verified, certified, or production-safe until external checks return Pass or Low Risk.

If any external scanner returns Warn or Fail, fix the flagged issue, rebuild artifacts, rerun local checks, push the fix, and re-run the external audit before promotion.
