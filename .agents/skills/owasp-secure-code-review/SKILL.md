---
name: owasp-secure-code-review
description: "OWASP Secure Code Review security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Secure Code Review controls or fixing related vulnerabilities. Secure Code Review is the process of manually examining source code to identify security vulnerabilities that automated tools often miss. It..."
---

# Secure Code Review Cheat Sheet

Secure Code Review is the process of manually examining source code to identify security vulnerabilities that automated tools often miss. It involves analyzing application logic, data flow, and implementation details...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Secure_Code_Review_Cheat_Sheet.md](./references/Secure_Code_Review_Cheat_Sheet.md)

## Key Sections

- Introduction
- Review Methodology
- Common Vulnerability Patterns
- Review Techniques
- Review Checklists
- Tools and Techniques
- Integration with SDLC
- Advanced Techniques

## Workflow

1. Read the relevant sections of [references/Secure_Code_Review_Cheat_Sheet.md](./references/Secure_Code_Review_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
