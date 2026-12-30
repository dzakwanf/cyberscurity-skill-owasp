---
name: owasp-dom-based-xss-prevention
description: "OWASP DOM based XSS Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening DOM based XSS Prevention controls or fixing related vulnerabilities. Commonly discussed, overlapping categories of XSS (Cross-Site Scripting) include:"
---

# DOM based XSS Prevention Cheat Sheet

Commonly discussed, overlapping categories of XSS (Cross-Site Scripting) include:

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/DOM_based_XSS_Prevention_Cheat_Sheet.md](./references/DOM_based_XSS_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- RULE \#1 - HTML Escape then JavaScript Escape Before Inserting Untrusted Data into HTML Subcontext within the Execution Context
- RULE \#2 - JavaScript Escape Before Inserting Untrusted Data into HTML Attribute Subcontext within the Execution Context
- RULE \#3 - Be Careful when Inserting Untrusted Data into the Event Handler and JavaScript code Subcontexts within an Execution Context
- RULE \#4 - JavaScript Escape Before Inserting Untrusted Data into the CSS Attribute Subcontext within the Execution Context
- RULE \#5 - URL Escape then JavaScript Escape Before Inserting Untrusted Data into URL Attribute Subcontext within the Execution Context
- RULE \#6 - Populate the DOM using safe JavaScript functions or properties
- RULE \#7 - Fixing DOM Cross-site Scripting Vulnerabilities
- Guidelines for Developing Secure Applications Utilizing JavaScript
- Common Problems Associated with Mitigating DOM Based XSS

## Workflow

1. Read the relevant sections of [references/DOM_based_XSS_Prevention_Cheat_Sheet.md](./references/DOM_based_XSS_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
