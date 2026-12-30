---
name: owasp-django-rest-framework
description: "OWASP Django REST Framework security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Django REST Framework controls or fixing related vulnerabilities. This cheat sheet provides Django REST Framework security advice for developers. It is a basic set of guidelines for Django REST developers who..."
---

# Django REST Framework (DRF) Cheat Sheet

This cheat sheet provides Django REST Framework security advice for developers. It is a basic set of guidelines for Django REST developers who need to secure fundamental aspects of an application.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Django_REST_Framework_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Django_REST_Framework_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Django_REST_Framework_Cheat_Sheet.md](./references/Django_REST_Framework_Cheat_Sheet.md)

## Key Sections

- Introduction
- What is a view in Django?
- Settings
- OWASP API Security Top 10 (2019)
- Other Security Risks
- Updating Django and DRF and Having a Process for Updating Dependencies
- SAST Tools

## Workflow

1. Read the relevant sections of [references/Django_REST_Framework_Cheat_Sheet.md](./references/Django_REST_Framework_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
