---
name: owasp-browser-extension-vulnerabilities
description: "OWASP Browser Extension Vulnerabilities security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Browser Extension Vulnerabilities controls or fixing related vulnerabilities. Browser extensions sometimes request more permissions than they actually need. This can grant them access to all tabs,..."
---

# Browser Extension Security Vulnerabilities Cheat Sheet

Browser extensions sometimes request more permissions than they actually need. This can grant them access to all tabs, browsing history, and even sensitive user data. If an extension is compromised, it could lead to...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Browser_Extension_Vulnerabilities_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Browser_Extension_Vulnerabilities_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Browser_Extension_Vulnerabilities_Cheat_Sheet.md](./references/Browser_Extension_Vulnerabilities_Cheat_Sheet.md)

## Key Sections

- 1. Permissions Overreach
- 2. Data Leakage
- 3. Cross-Site Scripting (XSS)
- 4. Insecure Communication
- 5. Code Injection
- 6. Malicious Updates
- 7. Third-Party Dependencies
- 8. Lack of Content Security Policy (CSP)
- 9. Insecure Storage
- 10. Insufficient Privacy Controls
- 11. DOM-based Data Skimming
- 12. Prototype-based Data Skimming
- 13. Insecure Message Passing

## Workflow

1. Read the relevant sections of [references/Browser_Extension_Vulnerabilities_Cheat_Sheet.md](./references/Browser_Extension_Vulnerabilities_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
