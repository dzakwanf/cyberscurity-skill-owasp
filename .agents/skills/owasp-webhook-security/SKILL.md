---
name: owasp-webhook-security
description: "OWASP Webhook Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Webhook Security controls or fixing related vulnerabilities. Webhooks are HTTP callbacks: a publisher pushes event notifications to a URL that a subscriber registered, so both parties run HTTP servers (Standard..."
---

# Webhook Security Cheat Sheet

Webhooks are HTTP callbacks: a publisher pushes event notifications to a URL that a subscriber registered, so both parties run HTTP servers (Standard Webhooks specification). A webhook endpoint is therefore a public,...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Webhook_Security_Cheat_Sheet.md](./references/Webhook_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Threat Model Summary
- Authenticating Deliveries
- Replay, Duplicates, and Abuse
- Endpoint Hardening
- Quick Reference Checklist
- Security Testing

## Workflow

1. Read the relevant sections of [references/Webhook_Security_Cheat_Sheet.md](./references/Webhook_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
