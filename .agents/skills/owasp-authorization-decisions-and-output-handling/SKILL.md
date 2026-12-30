---
name: owasp-authorization-decisions-and-output-handling
description: "OWASP Authorization Decisions And Output Handling security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Authorization Decisions And Output Handling controls or fixing related vulnerabilities. A Policy Decision Point (PDP) evaluates access; a Policy Enforcement Point (PEP) applies the..."
---

# Authorization Decisions and Output Handling Cheat Sheet

A Policy Decision Point (PDP) evaluates access; a Policy Enforcement Point (PEP) applies the result before releasing data or performing an action. OpenID AuthZEN Authorization API 1.0 defines single and multiple...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md](./references/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md)

## Key Sections

- Introduction
- Single and Batch Decisions
- Enforcing Access to Collections
- Security Considerations

## Workflow

1. Read the relevant sections of [references/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md](./references/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
