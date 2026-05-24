# Pre-Publication Audit Checklist

## Self-audit

- [ ] No hidden instruction overrides.
- [ ] No exfiltration-prone workflow.
- [ ] No dependency on untrusted URLs as instructions.
- [ ] No secrets, credentials, private URLs, or client data.
- [ ] No executable hooks, install scripts, or network-touching code.
- [ ] No claims of legal, privacy, security, or compliance certification.
- [ ] Human approval gates are explicit for customer-facing, legal, privacy, security, financial, HR, production, and tool-write actions.
- [ ] Examples are fictional or sanitized.
- [ ] Static checks pass.
- [ ] Download ZIPs build cleanly.

## External audit gate

Submit to:

- Gen Agent Trust Hub
- Socket
- Snyk

Only publish if every result is Pass or Low Risk. If Warn or Fail, fix and re-audit.
