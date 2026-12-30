---
name: owasp-multifactor-authentication
description: "OWASP Multifactor Authentication security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Multifactor Authentication controls or fixing related vulnerabilities. Multifactor Authentication (MFA) requires evidence from at least two distinct authentication factors: something you know, something..."
---

# Multifactor Authentication Cheat Sheet

Multifactor Authentication (MFA) requires evidence from at least two distinct authentication factors: something you know, something you have, and something you are. Location and other risk signals can inform...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Multifactor_Authentication_Cheat_Sheet.md](./references/Multifactor_Authentication_Cheat_Sheet.md)

## Key Sections

- Introduction
- Advantages
- Disadvantages
- Quick Recommendations
- Implementing MFA
- Something You Know
- Something You Have
- Something You Are
- Somewhere You Are
- Something You Do
- Adaptive or Risk-Based Authentication
- MFA Attack Patterns and Mitigations

## Workflow

1. Read the relevant sections of [references/Multifactor_Authentication_Cheat_Sheet.md](./references/Multifactor_Authentication_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
