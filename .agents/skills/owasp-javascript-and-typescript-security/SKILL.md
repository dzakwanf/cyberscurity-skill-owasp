---
name: owasp-javascript-and-typescript-security
description: "OWASP JavaScript and TypeScript Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening JavaScript and TypeScript Security controls or fixing related vulnerabilities. This cheat sheet lists secure development practices for JavaScript and TypeScript that apply everywhere the language..."
---

# JavaScript and TypeScript Security Cheat Sheet

This cheat sheet lists secure development practices for JavaScript and TypeScript that apply everywhere the language runs: browsers, hybrid apps, server-side Node.js, and any other runtime that implements the...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/JavaScript_and_TypeScript_Security_Cheat_Sheet.md](./references/JavaScript_and_TypeScript_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Related Cheat Sheets (Top-Level Links)
- Dangerous Language Surface
- Object and Property Safety (Including Prototype Pollution)
- DOM Sinks and Output Context
- Async Error Handling, Messaging, and Origin Checks
- TypeScript-Specific Caveats
- Linting and Dependency Tooling

## Workflow

1. Read the relevant sections of [references/JavaScript_and_TypeScript_Security_Cheat_Sheet.md](./references/JavaScript_and_TypeScript_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
