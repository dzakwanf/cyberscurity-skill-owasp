---
name: owasp-credential-stuffing-prevention
description: "OWASP Credential Stuffing Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Credential Stuffing Prevention controls or fixing related vulnerabilities. This cheatsheet covers defenses against two common types of authentication-related attacks: credential stuffing and password..."
---

# Credential Stuffing Prevention Cheat Sheet

This cheatsheet covers defenses against two common types of authentication-related attacks: credential stuffing and password spraying. Although these are separate, distinct attacks, in many cases the defenses that...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Credential_Stuffing_Prevention_Cheat_Sheet.md](./references/Credential_Stuffing_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Multi-Factor Authentication
- Alternative Defenses
- Defense in Depth & Metrics

## Workflow

1. Read the relevant sections of [references/Credential_Stuffing_Prevention_Cheat_Sheet.md](./references/Credential_Stuffing_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
