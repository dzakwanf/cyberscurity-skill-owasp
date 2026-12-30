---
name: owasp-laravel
description: "OWASP Laravel security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Laravel controls or fixing related vulnerabilities. This Cheatsheet intends to provide security tips to developers building Laravel applications. It aims to cover all common vulnerabilities and how to ensure that your..."
---

# Laravel Cheat Sheet

This Cheatsheet intends to provide security tips to developers building Laravel applications. It aims to cover all common vulnerabilities and how to ensure that your Laravel applications are secure.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Laravel_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Laravel_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Laravel_Cheat_Sheet.md](./references/Laravel_Cheat_Sheet.md)

## Key Sections

- Introduction
- The Basics
- Cookie Security and Session Management
- Authentication
- Mass Assignment
- SQL Injection
- Cross Site Scripting (XSS)
- Unrestricted File Uploads
- Path Traversal
- Open Redirection
- Cross Site Request Forgery (CSRF)
- Command Injection
- Other Injections
- Rate Limiting

## Workflow

1. Read the relevant sections of [references/Laravel_Cheat_Sheet.md](./references/Laravel_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
