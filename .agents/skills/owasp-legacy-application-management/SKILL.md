---
name: owasp-legacy-application-management
description: "OWASP Legacy Application Management security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Legacy Application Management controls or fixing related vulnerabilities. Legacy applications are applications that are recognized as being outdated but remain in active use by an organization. This..."
---

# Legacy Application Management Cheat Sheet

Legacy applications are applications that are recognized as being outdated but remain in active use by an organization. This may occur if a viable alternative to the application is not available, replacement is...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Legacy_Application_Management_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Legacy_Application_Management_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Legacy_Application_Management_Cheat_Sheet.md](./references/Legacy_Application_Management_Cheat_Sheet.md)

## Key Sections

- Introduction
- Inventory and Asset Management
- Authentication/Authorization
- Vulnerability Management
- Data Storage
- Ensuring Maintainability
- Change Management
- Continuous Monitoring and Incident Response

## Workflow

1. Read the relevant sections of [references/Legacy_Application_Management_Cheat_Sheet.md](./references/Legacy_Application_Management_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
