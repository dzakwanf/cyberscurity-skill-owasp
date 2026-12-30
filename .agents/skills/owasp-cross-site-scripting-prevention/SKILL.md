---
name: owasp-cross-site-scripting-prevention
description: "OWASP Cross Site Scripting Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Cross Site Scripting Prevention controls or fixing related vulnerabilities. This cheat sheet helps developers prevent XSS vulnerabilities."
---

# Cross Site Scripting Prevention Cheat Sheet

This cheat sheet helps developers prevent XSS vulnerabilities.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Cross_Site_Scripting_Prevention_Cheat_Sheet.md](./references/Cross_Site_Scripting_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Framework Security
- XSS Defense Philosophy
- Output Encoding
- HTML Sanitization
- Safe Sinks
- Other Controls
- Common Anti-patterns: Ineffective Approaches to Avoid

## Workflow

1. Read the relevant sections of [references/Cross_Site_Scripting_Prevention_Cheat_Sheet.md](./references/Cross_Site_Scripting_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
