---
name: owasp-forgot-password
description: "OWASP Forgot Password security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Forgot Password controls or fixing related vulnerabilities. In order to implement a proper user management system, systems integrate a Forgot Password service that allows the user to request a password reset."
---

# Forgot Password Cheat Sheet

In order to implement a proper user management system, systems integrate a Forgot Password service that allows the user to request a password reset.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Forgot_Password_Cheat_Sheet.md](./references/Forgot_Password_Cheat_Sheet.md)

## Key Sections

- Introduction
- Forgot Password Service
- Methods
- Account Lockout

## Workflow

1. Read the relevant sections of [references/Forgot_Password_Cheat_Sheet.md](./references/Forgot_Password_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
