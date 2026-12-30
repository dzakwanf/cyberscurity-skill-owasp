---
name: owasp-multi-tenant-security
description: "OWASP Multi Tenant Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Multi Tenant Security controls or fixing related vulnerabilities. Multi-tenant applications serve multiple customers (tenants) from a shared infrastructure, codebase, and often shared databases. This..."
---

# Multi-Tenant Application Security Cheat Sheet

Multi-tenant applications serve multiple customers (tenants) from a shared infrastructure, codebase, and often shared databases. This architecture is the foundation of modern SaaS platforms, offering cost efficiency...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Multi_Tenant_Security_Cheat_Sheet.md](./references/Multi_Tenant_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Key Risks
- Best Practices
- Do's and Don'ts

## Workflow

1. Read the relevant sections of [references/Multi_Tenant_Security_Cheat_Sheet.md](./references/Multi_Tenant_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
