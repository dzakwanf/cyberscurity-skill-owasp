---
name: owasp-dom-clobbering-prevention
description: "OWASP DOM Clobbering Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening DOM Clobbering Prevention controls or fixing related vulnerabilities. DOM Clobbering is a type of code-reuse, HTML-only injection attack, where attackers confuse a web application by injecting HTML..."
---

# DOM Clobbering Prevention Cheat Sheet

DOM Clobbering is a type of code-reuse, HTML-only injection attack, where attackers confuse a web application by injecting HTML elements whose id or name attribute matches the name of security-sensitive variables or...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/DOM_Clobbering_Prevention_Cheat_Sheet.md](./references/DOM_Clobbering_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Background
- Summary of Guidelines
- Mitigation Techniques
- Secure Coding Guidelines

## Workflow

1. Read the relevant sections of [references/DOM_Clobbering_Prevention_Cheat_Sheet.md](./references/DOM_Clobbering_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
