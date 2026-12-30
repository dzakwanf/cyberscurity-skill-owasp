---
name: owasp-json-web-token
description: "OWASP JSON Web Token security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening JSON Web Token controls or fixing related vulnerabilities. This cheat sheet provides tips to prevent common security issues when using JSON Web Tokens (JWT)."
---

# JSON Web Token Cheat Sheet

This cheat sheet provides tips to prevent common security issues when using JSON Web Tokens (JWT).

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/JSON_Web_Token_Cheat_Sheet.md](./references/JSON_Web_Token_Cheat_Sheet.md)

## Key Sections

- Introduction
- Token Structure
- Considerations about using JWTs
- Threats on JWTs
- JWT revocation
- Replay protection
- Token Confidentiality and JWE

## Workflow

1. Read the relevant sections of [references/JSON_Web_Token_Cheat_Sheet.md](./references/JSON_Web_Token_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
