---
name: owasp-websocket-security
description: "OWASP WebSocket Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening WebSocket Security controls or fixing related vulnerabilities. WebSockets enable real-time, bidirectional communication between clients and servers, powering applications like chat systems, live trading..."
---

# WebSocket Security Cheat Sheet

WebSockets enable real-time, bidirectional communication between clients and servers, powering applications like chat systems, live trading platforms, and collaborative tools. Unlike traditional HTTP requests,...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/WebSocket_Security_Cheat_Sheet.md](./references/WebSocket_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Primary Defenses

## Workflow

1. Read the relevant sections of [references/WebSocket_Security_Cheat_Sheet.md](./references/WebSocket_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
