---
name: owasp-xpath-injection-prevention
description: "OWASP XPath Injection Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening XPath Injection Prevention controls or fixing related vulnerabilities. XPath selects data from XML documents. XPath injection occurs when external input becomes part of an expression's syntax, allowing..."
---

# XPath Injection Prevention Cheat Sheet

XPath selects data from XML documents. XPath injection occurs when external input becomes part of an expression's syntax, allowing it to change the query's meaning. Prevent it by keeping expressions under application...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/XPath_Injection_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/XPath_Injection_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/XPath_Injection_Prevention_Cheat_Sheet.md](./references/XPath_Injection_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Bind Values to Fixed Expressions
- Keep Query Structure Under Application Control
- Limit Exposure and Review Usage
- Other Examples

## Workflow

1. Read the relevant sections of [references/XPath_Injection_Prevention_Cheat_Sheet.md](./references/XPath_Injection_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
