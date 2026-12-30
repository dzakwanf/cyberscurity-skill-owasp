---
name: owasp-logging-vocabulary
description: "OWASP Logging Vocabulary security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Logging Vocabulary controls or fixing related vulnerabilities. This document proposes a standard vocabulary for logging security events. The intent is to simplify monitoring and alerting such that, assuming..."
---

# Application Logging Vocabulary Cheat Sheet

This document proposes a standard vocabulary for logging security events. The intent is to simplify monitoring and alerting such that, assuming developers trap errors and log them using this vocabulary, monitoring...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Logging_Vocabulary_Cheat_Sheet.md](./references/Logging_Vocabulary_Cheat_Sheet.md)

## Key Sections

- Overview
- Assumptions
- Getting Started
- Format
- The Vocabulary
- Authentication [AUTHN]
- Authorization [AUTHZ]
- Encryption/Decryption [CRYPT]
- Excessive Use [EXCESS]
- File Upload [UPLOAD]
- Input Validation [INPUT]
- Malicious Behavior [MALICIOUS]
- MCP Servers [MCP]
- Privilege Changes [PRIVILEGE]

## Workflow

1. Read the relevant sections of [references/Logging_Vocabulary_Cheat_Sheet.md](./references/Logging_Vocabulary_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
