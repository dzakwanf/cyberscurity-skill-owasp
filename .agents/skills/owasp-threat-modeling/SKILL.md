---
name: owasp-threat-modeling
description: "OWASP Threat Modeling security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Threat Modeling controls or fixing related vulnerabilities. Threat modeling is an important concept for modern application developers to understand. The goal of this cheatsheet is to provide a concise, but..."
---

# Threat Modeling Cheat Sheet

Threat modeling is an important concept for modern application developers to understand. The goal of this cheatsheet is to provide a concise, but actionable, reference for both those new to threat modeling and those...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Threat_Modeling_Cheat_Sheet.md](./references/Threat_Modeling_Cheat_Sheet.md)

## Key Sections

- Introduction
- Overview
- Advantages
- Addressing Each Question
- Threat Modeling and the Development Team

## Workflow

1. Read the relevant sections of [references/Threat_Modeling_Cheat_Sheet.md](./references/Threat_Modeling_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
