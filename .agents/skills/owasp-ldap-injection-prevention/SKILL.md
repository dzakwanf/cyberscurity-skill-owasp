---
name: owasp-ldap-injection-prevention
description: "OWASP LDAP Injection Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening LDAP Injection Prevention controls or fixing related vulnerabilities. The Lightweight Directory Access Protocol (LDAP) allows an application to remotely perform operations such as searching and modifying..."
---

# LDAP Injection Prevention Cheat Sheet

The Lightweight Directory Access Protocol (LDAP) allows an application to remotely perform operations such as searching and modifying records in directories. LDAP injection results from inadequate input sanitization...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/LDAP_Injection_Prevention_Cheat_Sheet.md](./references/LDAP_Injection_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Primary Defenses
- Additional Defenses
- How to test for the issue

## Workflow

1. Read the relevant sections of [references/LDAP_Injection_Prevention_Cheat_Sheet.md](./references/LDAP_Injection_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
