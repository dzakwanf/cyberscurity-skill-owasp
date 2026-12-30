---
name: owasp-automotive-security
description: "OWASP Automotive Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Automotive Security controls or fixing related vulnerabilities. This cheat sheet helps developers secure vehicle electronic control units (ECUs), connected services, and companion apps. Start with a threat..."
---

# Automotive Security Cheat Sheet

This cheat sheet helps developers secure vehicle electronic control units (ECUs), connected services, and companion apps. Start with a threat model: map external connections, diagnostic access, sensitive data, and...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Automotive_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Automotive_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Automotive_Security_Cheat_Sheet.md](./references/Automotive_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Protect Communications and Inputs
- Verify Software and Updates
- Restrict Access and Protect Data
- Test and Maintain Security

## Workflow

1. Read the relevant sections of [references/Automotive_Security_Cheat_Sheet.md](./references/Automotive_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
