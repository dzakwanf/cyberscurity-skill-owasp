---
name: owasp-business-logic-security
description: "OWASP Business Logic Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Business Logic Security controls or fixing related vulnerabilities. Business logic vulnerabilities are flaws in the way an application implements its intended workflow. They aren't missing input..."
---

# Business Logic Security Cheat Sheet

Business logic vulnerabilities are flaws in the way an application implements its intended workflow. They aren't missing input sanitization or unescaped output. The code does what the developer told it to do, but...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Business_Logic_Security_Cheat_Sheet.md](./references/Business_Logic_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Why Business Logic Flaws Are Different
- Always Re-derive Security-relevant Values Server-side
- Enforce Workflows as Explicit State Machines
- Prevent Race Conditions on Sensitive Operations
- Protect Abuse-friendly Features
- Threat Model from the Business Process
- Authorization at the Business-logic Layer
- Validate Inputs for Business Meaning, Not Just Format
- Observability and Anomaly Detection
- Testing Business Logic
- Common Examples of Business Logic Flaws
- Summary Checklist

## Workflow

1. Read the relevant sections of [references/Business_Logic_Security_Cheat_Sheet.md](./references/Business_Logic_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
