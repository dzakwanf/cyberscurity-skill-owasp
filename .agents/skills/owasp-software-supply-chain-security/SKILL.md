---
name: owasp-software-supply-chain-security
description: "OWASP Software Supply Chain Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Software Supply Chain Security controls or fixing related vulnerabilities. No piece of software is developed in a vacuum; regardless of the technologies used to develop it, software is embedded in a..."
---

# Software Supply Chain Security

No piece of software is developed in a vacuum; regardless of the technologies used to develop it, software is embedded in a Software Supply Chain (SSC). According to NIST, an entity's SSC can be defined as "a...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Software_Supply_Chain_Security_Cheat_Sheet.md](./references/Software_Supply_Chain_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Overview of Threat Landscape
- Mitigations and Security Best Practices

## Workflow

1. Read the relevant sections of [references/Software_Supply_Chain_Security_Cheat_Sheet.md](./references/Software_Supply_Chain_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
