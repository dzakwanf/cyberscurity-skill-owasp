---
name: owasp-virtual-patching
description: "OWASP Virtual Patching security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Virtual Patching controls or fixing related vulnerabilities. The goal with this cheat Sheet is to present a concise virtual patching framework that organizations can follow to maximize the timely implementation of..."
---

# Virtual Patching Cheat Sheet

The goal with this cheat Sheet is to present a concise virtual patching framework that organizations can follow to maximize the timely implementation of mitigation protections.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Virtual_Patching_Cheat_Sheet.md](./references/Virtual_Patching_Cheat_Sheet.md)

## Key Sections

- Introduction
- Definition: Virtual Patching
- Why Not Just Fix the Code
- Value of Virtual Patching
- Virtual Patching Tools
- A Virtual Patching Methodology
- Example Public Vulnerability
- Preparation Phase
- Identification Phase
- Analysis Phase
- Virtual Patch Creation Phase
- Implementation/Testing Phase
- Recovery/Follow-Up Phase

## Workflow

1. Read the relevant sections of [references/Virtual_Patching_Cheat_Sheet.md](./references/Virtual_Patching_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
