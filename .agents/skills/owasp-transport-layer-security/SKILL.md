---
name: owasp-transport-layer-security
description: "OWASP Transport Layer Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Transport Layer Security controls or fixing related vulnerabilities. This cheat sheet provides guidance on implementing transport layer protection for applications using Transport Layer Security (TLS). It..."
---

# Transport Layer Security Cheat Sheet

This cheat sheet provides guidance on implementing transport layer protection for applications using Transport Layer Security (TLS). It primarily focuses on how to use TLS to protect clients connecting to a web...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Transport_Layer_Security_Cheat_Sheet.md](./references/Transport_Layer_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Server Configuration
- Certificates
- Application

## Workflow

1. Read the relevant sections of [references/Transport_Layer_Security_Cheat_Sheet.md](./references/Transport_Layer_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
