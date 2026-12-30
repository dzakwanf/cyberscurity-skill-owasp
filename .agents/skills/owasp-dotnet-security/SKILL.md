---
name: owasp-dotnet-security
description: "OWASP DotNet Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening DotNet Security controls or fixing related vulnerabilities. This cheat sheet focuses on security decisions for modern .NET and ASP.NET Core. Guidance for existing .NET Framework applications is separated at the end."
---

# DotNet Security Cheat Sheet

This cheat sheet focuses on security decisions for modern .NET and ASP.NET Core. Guidance for existing .NET Framework applications is separated at the end.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/DotNet_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/DotNet_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/DotNet_Security_Cheat_Sheet.md](./references/DotNet_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Authentication and authorization
- Input handling
- Data protection
- Configuration and deployment
- Legacy .NET Framework

## Workflow

1. Read the relevant sections of [references/DotNet_Security_Cheat_Sheet.md](./references/DotNet_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
