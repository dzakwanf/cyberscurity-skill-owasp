---
name: owasp-bean-validation
description: "OWASP Bean Validation security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Bean Validation controls or fixing related vulnerabilities. Jakarta Bean Validation lets you declare input constraints once on a Java model and apply them wherever that model is validated. Check authorization and..."
---

# Bean Validation Cheat Sheet

Jakarta Bean Validation lets you declare input constraints once on a Java model and apply them wherever that model is validated. Check authorization and business rules separately, even when input passes validation....

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Bean_Validation_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Bean_Validation_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Bean_Validation_Cheat_Sheet.md](./references/Bean_Validation_Cheat_Sheet.md)

## Key Sections

- Introduction
- Setup
- Choosing built-in constraints
- Combining constraints and applying validation
- Cascading validation
- Handling validation errors
- Provider-specific and custom constraints

## Workflow

1. Read the relevant sections of [references/Bean_Validation_Cheat_Sheet.md](./references/Bean_Validation_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
