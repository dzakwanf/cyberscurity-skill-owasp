---
name: owasp-sql-injection-prevention
description: "OWASP SQL Injection Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening SQL Injection Prevention controls or fixing related vulnerabilities. A SQL injection attack occurs when untrusted data (usually strings) becomes part of a query's SQL syntax, modifying the logic of the SQL..."
---

# SQL Injection Prevention Cheat Sheet

A SQL injection attack occurs when untrusted data (usually strings) becomes part of a query's SQL syntax, modifying the logic of the SQL request.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/SQL_Injection_Prevention_Cheat_Sheet.md](./references/SQL_Injection_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Examples of injections
- Primary Defenses
- Hardening
- Testing and detection

## Workflow

1. Read the relevant sections of [references/SQL_Injection_Prevention_Cheat_Sheet.md](./references/SQL_Injection_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
