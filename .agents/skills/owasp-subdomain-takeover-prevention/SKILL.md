---
name: owasp-subdomain-takeover-prevention
description: "OWASP Subdomain Takeover Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Subdomain Takeover Prevention controls or fixing related vulnerabilities. Subdomain takeover is a vulnerability that occurs when a DNS record (typically a CNAME) points to a cloud resource or..."
---

# Subdomain Takeover Prevention Cheat Sheet

Subdomain takeover is a vulnerability that occurs when a DNS record (typically a CNAME) points to a cloud resource or third-party service that has been deprovisioned or no longer exists. An attacker can claim the...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Subdomain_Takeover_Prevention_Cheat_Sheet.md](./references/Subdomain_Takeover_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- How Subdomain Takeover Works
- Cloud Provider Vulnerability Reference
- Prevention Strategies
- Monitoring and Detection
- Incident Response

## Workflow

1. Read the relevant sections of [references/Subdomain_Takeover_Prevention_Cheat_Sheet.md](./references/Subdomain_Takeover_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
