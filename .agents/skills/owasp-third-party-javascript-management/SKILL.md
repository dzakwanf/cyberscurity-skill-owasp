---
name: owasp-third-party-javascript-management
description: "OWASP Third Party Javascript Management security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Third Party Javascript Management controls or fixing related vulnerabilities. Tags, aka marketing tags, analytics tags etc. are small bits of JavaScript on a web page. They can also be HTML image..."
---

# Third Party JavaScript Management Cheat Sheet

Tags, aka marketing tags, analytics tags etc. are small bits of JavaScript on a web page. They can also be HTML image elements when JavaScript is disabled. The reason for them is to collect data on the web user...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Third_Party_Javascript_Management_Cheat_Sheet.md](./references/Third_Party_Javascript_Management_Cheat_Sheet.md)

## Key Sections

- Introduction
- Major risks
- Third-party JavaScript Deployment Architectures
- Security Defense Considerations
- MarTechSec
- MarSecOps

## Workflow

1. Read the relevant sections of [references/Third_Party_Javascript_Management_Cheat_Sheet.md](./references/Third_Party_Javascript_Management_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
