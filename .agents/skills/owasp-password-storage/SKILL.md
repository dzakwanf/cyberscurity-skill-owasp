---
name: owasp-password-storage
description: "OWASP Password Storage security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Password Storage controls or fixing related vulnerabilities. This cheat sheet advises you on the proper methods for storing passwords for authentication. When passwords are stored, they must be protected from an..."
---

# Password Storage Cheat Sheet

This cheat sheet advises you on the proper methods for storing passwords for authentication. When passwords are stored, they must be protected from an attacker even if the application or database is compromised....

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Password_Storage_Cheat_Sheet.md](./references/Password_Storage_Cheat_Sheet.md)

## Key Sections

- Introduction
- Background
- Methods for Enhancing Password Storage
- Password Hashing Algorithms
- Upgrading Legacy Hashes

## Workflow

1. Read the relevant sections of [references/Password_Storage_Cheat_Sheet.md](./references/Password_Storage_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
