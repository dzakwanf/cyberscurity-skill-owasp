---
name: owasp-oauth2
description: "OWASP OAuth2 security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening OAuth2 controls or fixing related vulnerabilities. This cheatsheet describes the best current security practices for OAuth 2.0 as derived from its RFC. OAuth became the standard for API protection and the basis for..."
---

# OAuth 2.0 Protocol Cheatsheet

This cheatsheet describes the best current security practices for OAuth 2.0 as derived from its RFC. OAuth became the standard for API protection and the basis for federated login using OpenID Connect. OpenID Connect...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/OAuth2_Cheat_Sheet.md](./references/OAuth2_Cheat_Sheet.md)

## Key Sections

- Terminology
- OAuth 2.0 Essential Basics
- PKCE - Proof Key for Code Exchange Mechanism
- Implicit Grant (DEPRECATED — DO NOT USE)
- Token Replay Prevention
- Access Token Privilege Restriction
- Resource Owner Password Credentials Grant
- Device Authorization Grant and Cross-Device Flows
- Client Authentication
- Other Recommendations

## Workflow

1. Read the relevant sections of [references/OAuth2_Cheat_Sheet.md](./references/OAuth2_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
