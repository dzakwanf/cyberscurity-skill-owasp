---
name: owasp-django-security
description: "OWASP Django Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Django Security controls or fixing related vulnerabilities. The Django framework is a powerful Python web framework, and it comes with built-in security features that can be used out-of-the-box to prevent common..."
---

# Django Security Cheat Sheet

The Django framework is a powerful Python web framework, and it comes with built-in security features that can be used out-of-the-box to prevent common web vulnerabilities. This cheat sheet lists actions and security...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Django_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Django_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Django_Security_Cheat_Sheet.md](./references/Django_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- General Recommendations
- Authentication
- Key Management
- Headers
- Content Security Policy
- Cookies
- Cross Site Request Forgery (CSRF)
- Cross Site Scripting (XSS)
- HTTPS
- Admin panel URL
- Django's built-in command check --deploy

## Workflow

1. Read the relevant sections of [references/Django_Security_Cheat_Sheet.md](./references/Django_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
