---
name: owasp-mcp-security
description: "OWASP MCP Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening MCP Security controls or fixing related vulnerabilities. The Model Context Protocol (MCP), introduced by Anthropic in November 2024, standardizes how AI applications (LLM clients) connect to external tools, data..."
---

# MCP (Model Context Protocol) Security Cheat Sheet

The Model Context Protocol (MCP), introduced by Anthropic in November 2024, standardizes how AI applications (LLM clients) connect to external tools, data sources, and services. Think of it as a universal interface...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/MCP_Security_Cheat_Sheet.md](./references/MCP_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Architecture Overview
- Key Risks
- Best Practices
- Do's and Don'ts

## Workflow

1. Read the relevant sections of [references/MCP_Security_Cheat_Sheet.md](./references/MCP_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
