---
name: owasp-cryptographic-storage
description: "OWASP Cryptographic Storage security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Cryptographic Storage controls or fixing related vulnerabilities. This article provides a simple model to follow when implementing solutions to protect data at rest."
---

# Cryptographic Storage Cheat Sheet

This article provides a simple model to follow when implementing solutions to protect data at rest.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Cryptographic_Storage_Cheat_Sheet.md](./references/Cryptographic_Storage_Cheat_Sheet.md)

## Key Sections

- Introduction
- Architectural Design
- Algorithms
- Key Management
- Key Storage

## Workflow

1. Read the relevant sections of [references/Cryptographic_Storage_Cheat_Sheet.md](./references/Cryptographic_Storage_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
