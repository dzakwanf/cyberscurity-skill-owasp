---
name: owasp-clickjacking-defense
description: "OWASP Clickjacking Defense security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Clickjacking Defense controls or fixing related vulnerabilities. This cheat sheet is intended to provide guidance for developers on how to defend against Clickjacking, also known as UI redress attacks."
---

# Clickjacking Defense Cheat Sheet

This cheat sheet is intended to provide guidance for developers on how to defend against Clickjacking, also known as UI redress attacks.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Clickjacking_Defense_Cheat_Sheet.md](./references/Clickjacking_Defense_Cheat_Sheet.md)

## Key Sections

- Introduction
- Defending with Content Security Policy (CSP) frame-ancestors directive
- Defending with X-Frame-Options Response Headers
- Defending with SameSite Cookies
- Defending against DoubleClickjacking
- Best-for-now Legacy Browser Frame Breaking Script
- window.confirm() Protection
- Insecure Non-Working Scripts DO NOT USE

## Workflow

1. Read the relevant sections of [references/Clickjacking_Defense_Cheat_Sheet.md](./references/Clickjacking_Defense_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
