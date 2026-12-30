---
name: owasp-docker-security
description: "OWASP Docker Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Docker Security controls or fixing related vulnerabilities. Docker is the most popular containerization technology. When used correctly, it can enhance security compared to running applications directly on the host..."
---

# Docker Security Cheat Sheet

Docker is the most popular containerization technology. When used correctly, it can enhance security compared to running applications directly on the host system. However, certain misconfigurations can reduce...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Docker_Security_Cheat_Sheet.md](./references/Docker_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Rules
- Podman as an alternative to Docker
- Stronger isolation with VM-based containers

## Workflow

1. Read the relevant sections of [references/Docker_Security_Cheat_Sheet.md](./references/Docker_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
