---
name: owasp-xs-leaks
description: "OWASP XS Leaks security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening XS Leaks controls or fixing related vulnerabilities. This article describes examples of attacks and defenses against cross-site leaks vulnerability (XS Leaks). Since this vulnerability is based on the core mechanism of..."
---

# Cross-site leaks Cheat Sheet

This article describes examples of attacks and defenses against cross-site leaks vulnerability (XS Leaks). Since this vulnerability is based on the core mechanism of modern web browsers, it's also called a browser...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/XS_Leaks_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/XS_Leaks_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/XS_Leaks_Cheat_Sheet.md](./references/XS_Leaks_Cheat_Sheet.md)

## Key Sections

- Introduction
- Attack vector
- Same Origin Policy (SOP)
- SameSite Cookies
- Attacks using the element ID attribute
- Attacks based on error events
- Attacks on postMessage communication
- Frame counting attacks
- Attacks using browser cache
- Quick recommendations

## Workflow

1. Read the relevant sections of [references/XS_Leaks_Cheat_Sheet.md](./references/XS_Leaks_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
