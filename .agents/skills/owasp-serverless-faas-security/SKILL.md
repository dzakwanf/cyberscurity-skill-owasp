---
name: owasp-serverless-faas-security
description: "OWASP Serverless FaaS Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Serverless FaaS Security controls or fixing related vulnerabilities. Serverless computing (Functions as a Service — FaaS) platforms such as AWS Lambda, Azure Functions, and Google Cloud Functions simplify..."
---

# Serverless / FaaS Security Cheat Sheet

Serverless computing (Functions as a Service — FaaS) platforms such as AWS Lambda, Azure Functions, and Google Cloud Functions simplify application development and scaling. However, the execution model (short-lived,...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Serverless_FaaS_Security_Cheat_Sheet.md](./references/Serverless_FaaS_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Key Risks
- Best Practices
- Do’s and Don’ts

## Workflow

1. Read the relevant sections of [references/Serverless_FaaS_Security_Cheat_Sheet.md](./references/Serverless_FaaS_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
