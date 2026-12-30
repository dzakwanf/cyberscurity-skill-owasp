---
name: owasp-pinning
description: "OWASP Pinning security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Pinning controls or fixing related vulnerabilities. The Pinning Cheat Sheet is a technical guide to implementing public key pinning. It provides clear, simple, actionable guidance for securing the communication channel in..."
---

# Pinning Cheat Sheet

The Pinning Cheat Sheet is a technical guide to implementing public key pinning. It provides clear, simple, actionable guidance for securing the communication channel in a hostile environment where actors could be...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Pinning_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Pinning_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Pinning_Cheat_Sheet.md](./references/Pinning_Cheat_Sheet.md)

## Key Sections

- Introduction
- What's the problem
- What Is Pinning
- Examples of Pinning

## Workflow

1. Read the relevant sections of [references/Pinning_Cheat_Sheet.md](./references/Pinning_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
