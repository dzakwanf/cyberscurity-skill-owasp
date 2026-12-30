---
name: owasp-server-side-request-forgery-prevention
description: "OWASP Server Side Request Forgery Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Server Side Request Forgery Prevention controls or fixing related vulnerabilities. The objective of the cheat sheet is to provide advice regarding the protection against Server Side Request..."
---

# Server-Side Request Forgery Prevention Cheat Sheet

The objective of the cheat sheet is to provide advice regarding the protection against Server Side Request Forgery (SSRF) attack.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md](./references/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Context
- Overview of a SSRF common flow
- Cases
- IMDSv2 in AWS
- Deny-list (Last Resort)
- Semgrep Rules
- Tools and code used for schemas

## Workflow

1. Read the relevant sections of [references/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md](./references/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
