---
name: owasp-saml-security
description: "OWASP SAML Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening SAML Security controls or fixing related vulnerabilities. The Security Assertion Markup Language (SAML) is an open standard for exchanging authorization and authentication information. The Web Browser SAML/SSO..."
---

# SAML Security Cheat Sheet

The Security Assertion Markup Language (SAML) is an open standard for exchanging authorization and authentication information. The Web Browser SAML/SSO Profile with Redirect/POST bindings is one of the most common...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/SAML_Security_Cheat_Sheet.md](./references/SAML_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Validate Message Confidentiality and Integrity
- Validate Protocol Usage
- Validate Protocol Processing Rules
- Validate Binding Implementation
- Validate Security Countermeasures
- Unsolicited Response (ie. IdP Initiated SSO) Considerations for Service Providers
- Identity Provider and Service Provider Considerations
- Input Validation
- Cryptography

## Workflow

1. Read the relevant sections of [references/SAML_Security_Cheat_Sheet.md](./references/SAML_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
