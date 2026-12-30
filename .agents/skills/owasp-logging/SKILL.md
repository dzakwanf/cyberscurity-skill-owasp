---
name: owasp-logging
description: "OWASP Logging security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Logging controls or fixing related vulnerabilities. This cheat sheet is focused on providing developers with concentrated guidance on building application logging mechanisms, especially related to security logging."
---

# Logging Cheat Sheet

This cheat sheet is focused on providing developers with concentrated guidance on building application logging mechanisms, especially related to security logging.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Logging_Cheat_Sheet.md](./references/Logging_Cheat_Sheet.md)

## Key Sections

- Introduction
- Purpose
- Design, implementation, and testing
- Deployment and operation
- Attacks on Logs

## Workflow

1. Read the relevant sections of [references/Logging_Cheat_Sheet.md](./references/Logging_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
