---
name: owasp-database-security
description: "OWASP Database Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Database Security controls or fixing related vulnerabilities. This cheat sheet provides guidance for securely configuring SQL databases such as MySQL, PostgreSQL, MariaDB, and Microsoft SQL Server. It is designed..."
---

# Database Security Cheat Sheet

This cheat sheet provides guidance for securely configuring SQL databases such as MySQL, PostgreSQL, MariaDB, and Microsoft SQL Server. It is designed primarily for application developers and system administrators...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Database_Security_Cheat_Sheet.md](./references/Database_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Protecting the Backend Database
- Configuring Secure Authentication
- Creating Secure Permissions
- Database Configuration and Hardening

## Workflow

1. Read the relevant sections of [references/Database_Security_Cheat_Sheet.md](./references/Database_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
