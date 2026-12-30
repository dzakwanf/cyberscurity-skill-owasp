---
name: owasp-deserialization
description: "OWASP Deserialization security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Deserialization controls or fixing related vulnerabilities. This article is focused on providing clear, actionable guidance for safely deserializing untrusted data in your applications."
---

# Deserialization Cheat Sheet

This article is focused on providing clear, actionable guidance for safely deserializing untrusted data in your applications.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Deserialization_Cheat_Sheet.md](./references/Deserialization_Cheat_Sheet.md)

## Key Sections

- Introduction
- What is Deserialization
- Guidance on Deserializing Objects Safely
- Language-Agnostic Methods for Deserializing Safely
- Detection Tools

## Workflow

1. Read the relevant sections of [references/Deserialization_Cheat_Sheet.md](./references/Deserialization_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
