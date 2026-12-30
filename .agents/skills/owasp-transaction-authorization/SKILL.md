---
name: owasp-transaction-authorization
description: "OWASP Transaction Authorization security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Transaction Authorization controls or fixing related vulnerabilities. This cheat sheet discusses how developers can secure transaction authorizations and prevent them from being bypassed. These guidelines..."
---

# Transaction Authorization Cheat Sheet

This cheat sheet discusses how developers can secure transaction authorizations and prevent them from being bypassed. These guidelines are for:

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Transaction_Authorization_Cheat_Sheet.md](./references/Transaction_Authorization_Cheat_Sheet.md)

## Key Sections

- Purpose and audience
- Introduction
- 1. Functional Guidelines
- 2. Non-functional guidelines
- Remarks

## Workflow

1. Read the relevant sections of [references/Transaction_Authorization_Cheat_Sheet.md](./references/Transaction_Authorization_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
