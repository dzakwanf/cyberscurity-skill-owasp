---
name: owasp-cookie-theft-mitigation
description: "OWASP Cookie Theft Mitigation security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Cookie Theft Mitigation controls or fixing related vulnerabilities. With the spread of 2FA and Passkey, the login process has become more robust, and even if an attacker steals only the password, it has..."
---

# Cookie Theft Mitigation Cheat Sheet

With the spread of 2FA and Passkey, the login process has become more robust, and even if an attacker steals only the password, it has become difficult to do a spoofing attack.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Cookie_Theft_Mitigation_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Cookie_Theft_Mitigation_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Cookie_Theft_Mitigation_Cheat_Sheet.md](./references/Cookie_Theft_Mitigation_Cheat_Sheet.md)

## Key Sections

- Introduction
- Cookie Theft Mitigation
- Device Bound Session Credentials

## Workflow

1. Read the relevant sections of [references/Cookie_Theft_Mitigation_Cheat_Sheet.md](./references/Cookie_Theft_Mitigation_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
