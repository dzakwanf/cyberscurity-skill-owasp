---
name: owasp-injection-prevention
description: "OWASP Injection Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Injection Prevention controls or fixing related vulnerabilities. This article is focused on providing clear, simple, actionable guidance for preventing injection flaws in your applications. Injection attacks,..."
---

# Injection Prevention Cheat Sheet

This article is focused on providing clear, simple, actionable guidance for preventing injection flaws in your applications. Injection attacks, for example SQL Injection, are unfortunately very common.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Injection_Prevention_Cheat_Sheet.md](./references/Injection_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Application Types
- Forms of Injection
- Injection Prevention Rules

## Workflow

1. Read the relevant sections of [references/Injection_Prevention_Cheat_Sheet.md](./references/Injection_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
