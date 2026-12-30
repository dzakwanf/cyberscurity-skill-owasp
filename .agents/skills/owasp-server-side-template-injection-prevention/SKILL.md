---
name: owasp-server-side-template-injection-prevention
description: "OWASP Server Side Template Injection Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Server Side Template Injection Prevention controls or fixing related vulnerabilities. Server-Side Template Injection (SSTI) happens when a server-side template engine evaluates untrusted..."
---

# Server-Side Template Injection Prevention Cheat Sheet

Server-Side Template Injection (SSTI) happens when a server-side template engine evaluates untrusted input as template code instead of rendering it as data (Common Weakness Enumeration CWE-1336). Engines such as...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Template_Injection_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Template_Injection_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Server_Side_Template_Injection_Prevention_Cheat_Sheet.md](./references/Server_Side_Template_Injection_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Prevention
- Engine Configuration
- User-Supplied Templates

## Workflow

1. Read the relevant sections of [references/Server_Side_Template_Injection_Prevention_Cheat_Sheet.md](./references/Server_Side_Template_Injection_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
