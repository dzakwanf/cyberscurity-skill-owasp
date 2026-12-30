---
name: owasp-secrets-management
description: "OWASP Secrets Management security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Secrets Management controls or fixing related vulnerabilities. Secrets are being used everywhere nowadays, especially with the popularity of the DevOps movement. Application Programming Interface (API) keys,..."
---

# Secrets Management Cheat Sheet

Secrets are being used everywhere nowadays, especially with the popularity of the DevOps movement. Application Programming Interface (API) keys, database credentials, Identity and Access Management (IAM) permissions,...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Secrets_Management_Cheat_Sheet.md](./references/Secrets_Management_Cheat_Sheet.md)

## Key Sections

- 1 Introduction
- 2 General Secrets Management
- 3 Continuous Integration (CI) and Continuous Deployment (CD)
- 4 Cloud Providers
- 5 Containers & Orchestrators
- 6 Implementation Guidance
- 7 Encryption
- 8 Detection
- 9 Incident Response
- 10 Related Cheat Sheets & further reading

## Workflow

1. Read the relevant sections of [references/Secrets_Management_Cheat_Sheet.md](./references/Secrets_Management_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
