---
name: owasp-micro-frontend-security
description: "OWASP Micro Frontend Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Micro Frontend Security controls or fixing related vulnerabilities. Micro-frontends combine independently deployed features in a host application, also called a shell. Separate repositories and deployment..."
---

# Micro-Frontend Security Cheat Sheet

Micro-frontends combine independently deployed features in a host application, also called a shell. Separate repositories and deployment teams do not create browser security boundaries: the same-origin policy...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Micro_Frontend_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Micro_Frontend_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Micro_Frontend_Security_Cheat_Sheet.md](./references/Micro_Frontend_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Choose and Enforce Runtime Boundaries
- Restrict Cross-Application Communication
- Enforce Backend Authorization and Limit Shared Data

## Workflow

1. Read the relevant sections of [references/Micro_Frontend_Security_Cheat_Sheet.md](./references/Micro_Frontend_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
