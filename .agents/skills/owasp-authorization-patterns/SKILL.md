---
name: owasp-authorization-patterns
description: "OWASP Authorization Patterns security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Authorization Patterns controls or fixing related vulnerabilities. Authorization patterns determine where an application decides and enforces access. A Policy Enforcement Point (PEP) protects an operation; a..."
---

# Authorization Patterns Cheat Sheet

Authorization patterns determine where an application decides and enforces access. A Policy Enforcement Point (PEP) protects an operation; a Policy Decision Point (PDP) evaluates the applicable policy. OpenID AuthZEN...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Patterns_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Patterns_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Authorization_Patterns_Cheat_Sheet.md](./references/Authorization_Patterns_Cheat_Sheet.md)

## Key Sections

- Introduction
- Service-Level Authorization
- Gateway and Proxy Enforcement
- PDP Deployment and Failure Behavior

## Workflow

1. Read the relevant sections of [references/Authorization_Patterns_Cheat_Sheet.md](./references/Authorization_Patterns_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
