---
name: owasp-authorization-policy-and-data-distribution
description: "OWASP Authorization Policy And Data Distribution security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Authorization Policy And Data Distribution controls or fixing related vulnerabilities. An authorization decision is only as reliable as its policy and input data. A Policy Decision Point..."
---

# Authorization Policy and Data Distribution Cheat Sheet

An authorization decision is only as reliable as its policy and input data. A Policy Decision Point (PDP) evaluates rules using attributes supplied by a Policy Enforcement Point (PEP) or an authoritative Policy...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.md](./references/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.md)

## Key Sections

- Introduction
- Define Ownership and Freshness Requirements
- Deliver Policies and Data
- Protect Distribution and Administration
- Freshness and Outages

## Workflow

1. Read the relevant sections of [references/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.md](./references/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
