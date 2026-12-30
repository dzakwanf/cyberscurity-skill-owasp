---
name: owasp-drone-security
description: "OWASP Drone Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Drone Security controls or fixing related vulnerabilities. Drone security is crucial due to their widespread adoption in industries such as military, construction, and community services. With the increasing use of..."
---

# Drone Security Cheat Sheet

Drone security is crucial due to their widespread adoption in industries such as military, construction, and community services. With the increasing use of drone swarms, even minor security lapses can lead to...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Drone_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Drone_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Drone_Security_Cheat_Sheet.md](./references/Drone_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Drone System Components
- Vulnerable Endpoints & Security Risks
- Secure Communication Protocols
- Summary

## Workflow

1. Read the relevant sections of [references/Drone_Security_Cheat_Sheet.md](./references/Drone_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
