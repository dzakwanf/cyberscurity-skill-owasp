---
name: owasp-nosql-security
description: "OWASP NoSQL Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening NoSQL Security controls or fixing related vulnerabilities. NoSQL databases (MongoDB, CouchDB, Cassandra etc.) power many modern applications with flexible schemas and horizontal scale. This cheat sheet summarizes..."
---

# NoSQL Security Cheat Sheet

NoSQL databases (MongoDB, CouchDB, Cassandra etc.) power many modern applications with flexible schemas and horizontal scale. This cheat sheet summarizes guidance to reduce risk when using NoSQL systems.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/NoSQL_Security_Cheat_Sheet.md](./references/NoSQL_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Threats & Common Failure Modes
- Secure-by-Design Principles
- Practical Defenses & Examples
- Quick NoSQL Security Checklist
- Do’s and Don’ts
- Examples of Dangerous Patterns (brief)

## Workflow

1. Read the relevant sections of [references/NoSQL_Security_Cheat_Sheet.md](./references/NoSQL_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
