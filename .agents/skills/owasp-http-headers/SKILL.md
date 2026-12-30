---
name: owasp-http-headers
description: "OWASP HTTP Headers security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening HTTP Headers controls or fixing related vulnerabilities. HTTP Headers are a great booster for web security with easy implementation. Proper HTTP response headers can help prevent security vulnerabilities like..."
---

# HTTP Security Response Headers Cheat Sheet

HTTP Headers are a great booster for web security with easy implementation. Proper HTTP response headers can help prevent security vulnerabilities like Cross-Site Scripting, Clickjacking, Information disclosure and more.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/HTTP_Headers_Cheat_Sheet.md](./references/HTTP_Headers_Cheat_Sheet.md)

## Key Sections

- Introduction
- Security Headers
- Adding HTTP Headers in Different Technologies
- Testing Proper Implementation of Security Headers

## Workflow

1. Read the relevant sections of [references/HTTP_Headers_Cheat_Sheet.md](./references/HTTP_Headers_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
