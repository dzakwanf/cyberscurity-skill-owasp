---
name: owasp-cors-security
description: "OWASP CORS Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening CORS Security controls or fixing related vulnerabilities. Browsers stop a page from reading responses from another origin unless that origin agrees. Cross-Origin Resource Sharing (CORS) is how a server agrees: it..."
---

# CORS Security Cheat Sheet

Browsers stop a page from reading responses from another origin unless that origin agrees. Cross-Origin Resource Sharing (CORS) is how a server agrees: it sends headers such as Access-Control-Allow-Origin and...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/CORS_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/CORS_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/CORS_Security_Cheat_Sheet.md](./references/CORS_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- What CORS Does and Doesn't Protect
- Allowing Origins
- Credentials
- Preflight and Caching
- Internal Network Services

## Workflow

1. Read the relevant sections of [references/CORS_Security_Cheat_Sheet.md](./references/CORS_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
