---
name: owasp-secure-cloud-architecture
description: "OWASP Secure Cloud Architecture security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Secure Cloud Architecture controls or fixing related vulnerabilities. This cheat sheet will discuss common and necessary security patterns to follow when creating and reviewing cloud architectures. Each..."
---

# Cloud Architecture Security Cheat Sheet

This cheat sheet will discuss common and necessary security patterns to follow when creating and reviewing cloud architectures. Each section will cover a specific security guideline or cloud design decision to...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Secure_Cloud_Architecture_Cheat_Sheet.md](./references/Secure_Cloud_Architecture_Cheat_Sheet.md)

## Key Sections

- Introduction
- Risk Analysis, Threat Modeling, and Attack Surface Assessments
- Public and Private Components
- Trust Boundaries
- Security Tooling
- Shared Responsibility Model

## Workflow

1. Read the relevant sections of [references/Secure_Cloud_Architecture_Cheat_Sheet.md](./references/Secure_Cloud_Architecture_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
