---
name: owasp-cloud-secrets-management
description: "OWASP Cloud Secrets Management security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Cloud Secrets Management controls or fixing related vulnerabilities. Cloud providers offer managed secrets services, such as AWS Secrets Manager, Google Cloud Secret Manager, and Azure Key Vault, that..."
---

# Cloud Secrets Management Cheat Sheet

Cloud providers offer managed secrets services, such as AWS Secrets Manager, Google Cloud Secret Manager, and Azure Key Vault, that integrate with the platform's identity and access management (IAM) and audit...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Cloud_Secrets_Management_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Cloud_Secrets_Management_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Cloud_Secrets_Management_Cheat_Sheet.md](./references/Cloud_Secrets_Management_Cheat_Sheet.md)

## Key Sections

- Introduction
- Choosing a Secret Management Service
- Envelope and Client-Side Encryption
- Identity and Access Management (IAM)
- API Limits

## Workflow

1. Read the relevant sections of [references/Cloud_Secrets_Management_Cheat_Sheet.md](./references/Cloud_Secrets_Management_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
