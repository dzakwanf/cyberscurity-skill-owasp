---
name: owasp-identity-propagation-patterns
description: "OWASP Identity Propagation Patterns security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Identity Propagation Patterns controls or fixing related vulnerabilities. Identity propagation carries authenticated user context between services. Choose a representation that each recipient can..."
---

# Identity Propagation Patterns Cheat Sheet

Identity propagation carries authenticated user context between services. Choose a representation that each recipient can validate and that limits where credentials can be used; OAuth security guidance recommends...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Identity_Propagation_Patterns_Cheat_Sheet.md](./references/Identity_Propagation_Patterns_Cheat_Sheet.md)

## Key Sections

- Introduction
- Validation at Each Boundary
- Propagation Patterns
- Privacy and Recommendation

## Workflow

1. Read the relevant sections of [references/Identity_Propagation_Patterns_Cheat_Sheet.md](./references/Identity_Propagation_Patterns_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
