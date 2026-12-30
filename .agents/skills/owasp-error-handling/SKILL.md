---
name: owasp-error-handling
description: "OWASP Error Handling security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Error Handling controls or fixing related vulnerabilities. Error messages help attackers when they expose stack traces, file paths, software versions, or database queries. Such details can reveal internal APIs,..."
---

# Error Handling Cheat Sheet

Error messages help attackers when they expose stack traces, file paths, software versions, or database queries. Such details can reveal internal APIs, connected services, and component versions and help refine an...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Error_Handling_Cheat_Sheet.md](./references/Error_Handling_Cheat_Sheet.md)

## Key Sections

- Introduction
- Decide What Callers See
- Handle Unexpected Failures Centrally
- Keep Internal Details Out of Responses
- Keep Diagnostics in Protected Logs
- Verification Checklist

## Workflow

1. Read the relevant sections of [references/Error_Handling_Cheat_Sheet.md](./references/Error_Handling_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
