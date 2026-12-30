---
name: owasp-nextjs-security
description: "OWASP Nextjs Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Nextjs Security controls or fixing related vulnerabilities. For the underlying runtime and secret handling, see the Node.js Security Cheat Sheet and Secrets Management Cheat Sheet."
---

# Next.js Security Cheat Sheet

For the underlying runtime and secret handling, see the Node.js Security Cheat Sheet and Secrets Management Cheat Sheet.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Nextjs_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Nextjs_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Nextjs_Security_Cheat_Sheet.md](./references/Nextjs_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Classify and Protect Server Entry Points
- Control Data Crossing into the Browser
- Scope Caches to Their Audiences
- Treat Next.js Configuration as Security Code
- Verify the Boundaries

## Workflow

1. Read the relevant sections of [references/Nextjs_Security_Cheat_Sheet.md](./references/Nextjs_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
