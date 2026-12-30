---
name: owasp-path-traversal-prevention
description: "OWASP Path Traversal Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Path Traversal Prevention controls or fixing related vulnerabilities. Path traversal happens when an application builds a file system path from user input and the input can make that path point outside..."
---

# Path Traversal Prevention Cheat Sheet

Path traversal happens when an application builds a file system path from user input and the input can make that path point outside the directory the application meant to use. Sequences such as ../, absolute paths,...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Path_Traversal_Prevention_Cheat_Sheet.md](./references/Path_Traversal_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Avoid User Input in File Paths
- Validate the Resolved Path
- Symbolic Links and Race Conditions
- Archive Extraction
- Windows Paths
- File Inclusion

## Workflow

1. Read the relevant sections of [references/Path_Traversal_Prevention_Cheat_Sheet.md](./references/Path_Traversal_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
