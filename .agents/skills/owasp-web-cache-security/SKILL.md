---
name: owasp-web-cache-security
description: "OWASP Web Cache Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Web Cache Security controls or fixing related vulnerabilities. HTTP caches improve performance by reusing stored responses in browsers, reverse proxies, content delivery networks (CDNs), and application data..."
---

# Web Cache Security Cheat Sheet

HTTP caches improve performance by reusing stored responses in browsers, reverse proxies, content delivery networks (CDNs), and application data stores. A cache becomes a security boundary when it serves a response...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Web_Cache_Security_Cheat_Sheet.md](./references/Web_Cache_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Key Risks
- Best Practices
- Do's and Don'ts

## Workflow

1. Read the relevant sections of [references/Web_Cache_Security_Cheat_Sheet.md](./references/Web_Cache_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
