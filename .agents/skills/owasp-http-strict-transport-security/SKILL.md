---
name: owasp-http-strict-transport-security
description: "OWASP HTTP Strict Transport Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening HTTP Strict Transport Security controls or fixing related vulnerabilities. HTTP Strict Transport Security (also named HSTS) is an opt-in security enhancement that is specified by a web application..."
---

# HTTP Strict Transport Security Cheat Sheet

HTTP Strict Transport Security (also named HSTS) is an opt-in security enhancement that is specified by a web application through the use of a special response header. Once a supported browser receives this header...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/HTTP_Strict_Transport_Security_Cheat_Sheet.md](./references/HTTP_Strict_Transport_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Threats
- Examples
- Problems
- Browser Support

## Workflow

1. Read the relevant sections of [references/HTTP_Strict_Transport_Security_Cheat_Sheet.md](./references/HTTP_Strict_Transport_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
