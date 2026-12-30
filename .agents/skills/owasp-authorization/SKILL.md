---
name: owasp-authorization
description: "OWASP Authorization security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Authorization controls or fixing related vulnerabilities. Authorization may be defined as \"the process of verifying that a requested action or service is approved for a specific entity\" (NIST). Authorization is..."
---

# Authorization Cheat Sheet

Authorization may be defined as "the process of verifying that a requested action or service is approved for a specific entity" (NIST). Authorization is distinct from authentication which is the process of verifying...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Authorization_Cheat_Sheet.md](./references/Authorization_Cheat_Sheet.md)

## Key Sections

- Introduction
- Recommendations

## Workflow

1. Read the relevant sections of [references/Authorization_Cheat_Sheet.md](./references/Authorization_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
