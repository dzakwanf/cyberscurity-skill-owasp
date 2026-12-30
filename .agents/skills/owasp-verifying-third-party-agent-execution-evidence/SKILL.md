---
name: owasp-verifying-third-party-agent-execution-evidence
description: "OWASP Verifying Third Party Agent Execution Evidence security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Verifying Third Party Agent Execution Evidence controls or fixing related vulnerabilities. This cheat sheet helps developers assess execution records supplied by an agent, a Model..."
---

# Verifying Third-Party Agent Execution Evidence Cheat Sheet

This cheat sheet helps developers assess execution records supplied by an agent, a Model Context Protocol (MCP) server, or a service they do not control. A supplier can sign a record that omits actions or describes a...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md](./references/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md)

## Key Sections

- Introduction
- Six Questions to Ask About an Execution Record
- Do's and Don'ts

## Workflow

1. Read the relevant sections of [references/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md](./references/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
