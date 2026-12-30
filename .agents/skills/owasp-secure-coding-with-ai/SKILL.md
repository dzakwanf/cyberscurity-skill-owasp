---
name: owasp-secure-coding-with-ai
description: "OWASP Secure Coding with AI security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Secure Coding with AI controls or fixing related vulnerabilities. AI coding tools have moved beyond code suggestion. In 2026, agentic coding tools (Claude Code, Cursor agent mode, Aider, Devin, Copilot..."
---

# Secure Coding with AI Cheat Sheet

AI coding tools have moved beyond code suggestion. In 2026, agentic coding tools (Claude Code, Cursor agent mode, Aider, Devin, Copilot Workspace, Codex) execute shell commands, install packages, edit files, run...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Secure_Coding_with_AI_Cheat_Sheet.md](./references/Secure_Coding_with_AI_Cheat_Sheet.md)

## Key Sections

- Introduction
- Threat Model and Trust Boundaries
- Section 1: Hallucinated Dependencies
- Section 2: Outdated Dependencies with Known CVEs
- Section 3: Indirect Prompt Injection in the Development Loop
- Section 4: MCP and Tool Security
- Section 5: Agent Runtime Sandboxing
- Section 6: Rules Files and Persistent Steering
- Section 7: Out-of-Scope Edits and Review Anchoring
- Section 8: Test Fabrication and Test Deletion
- Section 9: Prompt Context Leakage and Sensitive Code Exposure
- Section 10: Prompt-to-Code Supply Chain Risk
- Section 11: CI/CD Agents and Confused Deputy Risk
- Section 12: Markdown, Link, and Unicode Injection

## Workflow

1. Read the relevant sections of [references/Secure_Coding_with_AI_Cheat_Sheet.md](./references/Secure_Coding_with_AI_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
