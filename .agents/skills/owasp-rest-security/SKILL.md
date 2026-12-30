---
name: owasp-rest-security
description: "OWASP REST Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening REST Security controls or fixing related vulnerabilities. REST (or REpresentational State Transfer) is an architectural style first described in Roy Fielding's Ph.D. dissertation on Architectural Styles and the..."
---

# REST Security Cheat Sheet

REST (or REpresentational State Transfer) is an architectural style first described in Roy Fielding's Ph.D. dissertation on Architectural Styles and the Design of Network-based Software Architectures.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/REST_Security_Cheat_Sheet.md](./references/REST_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- HTTPS
- Access Control
- JWT
- API Keys
- Restrict HTTP methods
- Preventing Out-of-Order API Execution
- Input validation
- Validate content types
- Management endpoints
- Error handling
- Audit logs
- Security Headers
- CORS

## Workflow

1. Read the relevant sections of [references/REST_Security_Cheat_Sheet.md](./references/REST_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
