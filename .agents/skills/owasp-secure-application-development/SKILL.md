---
name: owasp-secure-application-development
description: "OWASP Secure Application Development security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Secure Application Development controls or fixing related vulnerabilities. This cheat sheet helps developers identify security concerns that apply to their application architecture and find..."
---

# Secure Application Development Cheat Sheet

This cheat sheet helps developers identify security concerns that apply to their application architecture and find actionable guidance in OWASP Cheat Sheets.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Secure_Application_Development_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Application_Development_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Secure_Application_Development_Cheat_Sheet.md](./references/Secure_Application_Development_Cheat_Sheet.md)

## Key Sections

- Introduction
- 1. Identity, Authentication, and Access Control
- 2. Input Handling and Injection Prevention
- 3. Cryptography and Sensitive Data Protection
- 4. Application Architecture and Communication Boundaries
- 5. Dependencies, Deployment, and Security Operations

## Workflow

1. Read the relevant sections of [references/Secure_Application_Development_Cheat_Sheet.md](./references/Secure_Application_Development_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
