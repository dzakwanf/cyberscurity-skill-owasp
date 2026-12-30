---
name: owasp-xml-external-entity-prevention
description: "OWASP XML External Entity Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening XML External Entity Prevention controls or fixing related vulnerabilities. XML External Entity (XXE) injection occurs when an XML processor resolves an external entity from untrusted input. This can..."
---

# XML External Entity Prevention Cheat Sheet

XML External Entity (XXE) injection occurs when an XML processor resolves an external entity from untrusted input. This can expose local files, cause server-side request forgery (SSRF), or exhaust resources. CWE-611...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/XML_External_Entity_Prevention_Cheat_Sheet.md](./references/XML_External_Entity_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- General Guidance
- C/C++
- ColdFusion
- Java
- .NET
- iOS
- PHP
- Python
- Semgrep Rules

## Workflow

1. Read the relevant sections of [references/XML_External_Entity_Prevention_Cheat_Sheet.md](./references/XML_External_Entity_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
