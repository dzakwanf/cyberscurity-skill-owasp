---
name: owasp-html5-security
description: "OWASP HTML5 Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening HTML5 Security controls or fixing related vulnerabilities. The following cheat sheet serves as a guide for implementing HTML 5 in a secure fashion."
---

# HTML5 Security Cheat Sheet

The following cheat sheet serves as a guide for implementing HTML 5 in a secure fashion.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/HTML5_Security_Cheat_Sheet.md](./references/HTML5_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Communication APIs
- Storage APIs
- Geolocation
- Web Workers
- Tabnabbing
- Sandboxed frames
- Credential and Personally Identifiable Information (PII) Input hints
- Offline Applications
- Progressive Enhancements and Graceful Degradation Risks
- HTTP Headers to enhance security

## Workflow

1. Read the relevant sections of [references/HTML5_Security_Cheat_Sheet.md](./references/HTML5_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
