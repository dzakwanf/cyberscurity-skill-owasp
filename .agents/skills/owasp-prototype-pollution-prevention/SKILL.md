---
name: owasp-prototype-pollution-prevention
description: "OWASP Prototype Pollution Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Prototype Pollution Prevention controls or fixing related vulnerabilities. Prototype Pollution is a critical vulnerability that can allow attackers to manipulate an application's JavaScript objects..."
---

# Prototype Pollution Prevention Cheat Sheet

Prototype Pollution is a critical vulnerability that can allow attackers to manipulate an application's JavaScript objects and properties, leading to serious security issues such as unauthorized access to data,...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Prototype_Pollution_Prevention_Cheat_Sheet.md](./references/Prototype_Pollution_Prevention_Cheat_Sheet.md)

## Key Sections

- Explanation
- Suggested protection mechanisms

## Workflow

1. Read the relevant sections of [references/Prototype_Pollution_Prevention_Cheat_Sheet.md](./references/Prototype_Pollution_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
