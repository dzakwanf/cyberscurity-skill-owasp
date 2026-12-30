---
name: owasp-vulnerable-dependency-management
description: "OWASP Vulnerable Dependency Management security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Vulnerable Dependency Management controls or fixing related vulnerabilities. The objective of the cheat sheet is to provide a proposal of approach regarding the handling of vulnerable third-party..."
---

# Vulnerable Dependency Management Cheat Sheet

The objective of the cheat sheet is to provide a proposal of approach regarding the handling of vulnerable third-party dependencies when they are detected, and this, depending on different situation.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Vulnerable_Dependency_Management_Cheat_Sheet.md](./references/Vulnerable_Dependency_Management_Cheat_Sheet.md)

## Key Sections

- Introduction
- Context
- Remark about the detection
- Remark about the security issue handling decision
- Cases
- Tools

## Workflow

1. Read the relevant sections of [references/Vulnerable_Dependency_Management_Cheat_Sheet.md](./references/Vulnerable_Dependency_Management_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
