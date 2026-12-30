---
name: owasp-session-management
description: "OWASP Session Management security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Session Management controls or fixing related vulnerabilities. Web Authentication, Session Management, and Access Control:"
---

# Session Management Cheat Sheet

Web Authentication, Session Management, and Access Control:

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Session_Management_Cheat_Sheet.md](./references/Session_Management_Cheat_Sheet.md)

## Key Sections

- Introduction
- Session ID Properties
- Session Management Implementation
- Cookies
- HTML5 Web Storage API
- Web Workers
- Session ID Life Cycle
- Session Expiration
- Reauthentication After Risk Events
- Additional Client-Side Defenses for Session Management
- Session Attacks Detection
- Session Management WAF Protections

## Workflow

1. Read the relevant sections of [references/Session_Management_Cheat_Sheet.md](./references/Session_Management_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
