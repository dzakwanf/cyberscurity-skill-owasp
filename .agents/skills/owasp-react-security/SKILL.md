---
name: owasp-react-security
description: "OWASP React Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening React Security controls or fixing related vulnerabilities. React escapes text values rendered through JSX by default, but raw HTML and URL-bearing props require additional controls (OWASP XSS Prevention Cheat Sheet,..."
---

# React Security Cheat Sheet

React escapes text values rendered through JSX by default, but raw HTML and URL-bearing props require additional controls (OWASP XSS Prevention Cheat Sheet, Framework Security). This cheat sheet covers React-specific...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/React_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/React_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/React_Security_Cheat_Sheet.md](./references/React_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Cross-Site Scripting (XSS) Prevention
- Sensitive Data Exposure
- Authentication and Authorization
- Server-Side Rendering Security
- Other Considerations
- Related Cheat Sheets

## Workflow

1. Read the relevant sections of [references/React_Security_Cheat_Sheet.md](./references/React_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
