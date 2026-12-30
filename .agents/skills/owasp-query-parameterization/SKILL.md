---
name: owasp-query-parameterization
description: "OWASP Query Parameterization security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Query Parameterization controls or fixing related vulnerabilities. SQL Injection is one of the most dangerous web vulnerabilities. As of the OWASP Top 10:2025, it is categorized under A05:2025-Injection."
---

# Query Parameterization Cheat Sheet

SQL Injection is one of the most dangerous web vulnerabilities. As of the OWASP Top 10:2025, it is categorized under A05:2025-Injection.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Query_Parameterization_Cheat_Sheet.md](./references/Query_Parameterization_Cheat_Sheet.md)

## Key Sections

- Introduction
- Parameterized Query Examples

## Workflow

1. Read the relevant sections of [references/Query_Parameterization_Cheat_Sheet.md](./references/Query_Parameterization_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
