---
name: owasp-ci-cd-security
description: "OWASP CI CD Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening CI CD Security controls or fixing related vulnerabilities. CI/CD pipelines and processes facilitate efficient, repeatable software builds and deployments; as such, they occupy an important role in the modern SDLC...."
---

# CI/CD Security Cheat Sheet

CI/CD pipelines and processes facilitate efficient, repeatable software builds and deployments; as such, they occupy an important role in the modern SDLC. However, given their importance and popularity, CI/CD...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/CI_CD_Security_Cheat_Sheet.md](./references/CI_CD_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Secure Configuration
- IAM
- Managing Third-Party Code
- Integrity Assurance
- Visibility and Monitoring

## Workflow

1. Read the relevant sections of [references/CI_CD_Security_Cheat_Sheet.md](./references/CI_CD_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
