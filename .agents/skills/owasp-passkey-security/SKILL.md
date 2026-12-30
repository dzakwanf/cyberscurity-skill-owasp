---
name: owasp-passkey-security
description: "OWASP Passkey Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Passkey Security controls or fixing related vulnerabilities. Passkeys are discoverable WebAuthn public key credentials used for passwordless authentication without sending a shared secret to the application. Web..."
---

# Passkey Security Cheat Sheet

Passkeys are discoverable WebAuthn public key credentials used for passwordless authentication without sending a shared secret to the application. Web applications exercise passkeys through WebAuthn. The...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Passkey_Security_Cheat_Sheet.md](./references/Passkey_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Understand the Security Model
- Secure Passkey Registration
- Secure Passkey Authentication
- Protect the Credential Lifecycle and Recovery
- Deployment and Review Checklist

## Workflow

1. Read the relevant sections of [references/Passkey_Security_Cheat_Sheet.md](./references/Passkey_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
