---
name: owasp-email-validation-and-verification
description: "OWASP Email Validation and Verification security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Email Validation and Verification controls or fixing related vulnerabilities. Email addresses are widely used as primary identifiers in authentication and account recovery workflows. Improper..."
---

# Email Validation and Verification in Identity Systems Cheat Sheet

Email addresses are widely used as primary identifiers in authentication and account recovery workflows. Improper handling of email validation, normalization, and verification can lead to account takeover, user...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Email_Validation_and_Verification_Cheat_Sheet.md](./references/Email_Validation_and_Verification_Cheat_Sheet.md)

## Key Sections

- Introduction
- Goals
- Threat Model
- Email Canonicalization
- Email Format Validation
- Unicode and IDN Considerations
- Case Sensitivity
- Email Ownership Verification
- Prevent Account Pre-Hijacking
- Password Reset Flows
- Email Change Workflows
- Anti-Enumeration Controls
- Temporary Email Abuse
- Email as an Authentication Factor

## Workflow

1. Read the relevant sections of [references/Email_Validation_and_Verification_Cheat_Sheet.md](./references/Email_Validation_and_Verification_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
