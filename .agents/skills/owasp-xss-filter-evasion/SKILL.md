---
name: owasp-xss-filter-evasion
description: "OWASP XSS Filter Evasion security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening XSS Filter Evasion controls or fixing related vulnerabilities. This article is a guide to Cross Site Scripting (XSS) testing for application security professionals. This cheat sheet was originally based on..."
---

# XSS Filter Evasion Cheat Sheet

This article is a guide to Cross Site Scripting (XSS) testing for application security professionals. This cheat sheet was originally based on RSnake's seminal XSS Cheat Sheet previously at:...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/XSS_Filter_Evasion_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/XSS_Filter_Evasion_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/XSS_Filter_Evasion_Cheat_Sheet.md](./references/XSS_Filter_Evasion_Cheat_Sheet.md)

## Key Sections

- Introduction
- Tests
- Legacy Browser Vectors
- Character Escape Sequences
- Methods to Bypass WAF – Cross-Site Scripting

## Workflow

1. Read the relevant sections of [references/XSS_Filter_Evasion_Cheat_Sheet.md](./references/XSS_Filter_Evasion_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
