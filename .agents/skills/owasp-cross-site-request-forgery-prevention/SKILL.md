---
name: owasp-cross-site-request-forgery-prevention
description: "OWASP Cross-Site Request Forgery Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Cross-Site Request Forgery Prevention controls or fixing related vulnerabilities. A Cross-Site Request Forgery (CSRF) attack occurs when a malicious web site, email, blog, instant message, or..."
---

# Cross-Site Request Forgery Prevention Cheat Sheet

A Cross-Site Request Forgery (CSRF) attack occurs when a malicious web site, email, blog, instant message, or program tricks an authenticated user's web browser into performing an unwanted action on a trusted site....

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md](./references/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Token-Based Mitigation
- Fetch Metadata headers
- Disallowing simple requests
- Dealing with Client-Side CSRF Attacks (IMPORTANT)
- Defense In Depth Techniques
- Possible CSRF Vulnerabilities in Login Forms
- JavaScript: Automatically Including CSRF Tokens as an AJAX Request Header

## Workflow

1. Read the relevant sections of [references/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md](./references/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
