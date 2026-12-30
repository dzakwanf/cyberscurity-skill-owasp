---
name: owasp-denial-of-service
description: "OWASP Denial of Service security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Denial of Service controls or fixing related vulnerabilities. This cheat sheet describes a methodology for handling denial of service (DoS) attacks on different layers. It also serves as a platform for further..."
---

# Denial of Service Cheat Sheet

This cheat sheet describes a methodology for handling denial of service (DoS) attacks on different layers. It also serves as a platform for further discussion and analysis, since there are many different ways to...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Denial_of_Service_Cheat_Sheet.md](./references/Denial_of_Service_Cheat_Sheet.md)

## Key Sections

- Introduction
- Application attacks
- Network attacks

## Workflow

1. Read the relevant sections of [references/Denial_of_Service_Cheat_Sheet.md](./references/Denial_of_Service_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
