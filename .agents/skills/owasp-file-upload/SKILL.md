---
name: owasp-file-upload
description: "OWASP File Upload security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening File Upload controls or fixing related vulnerabilities. File upload is becoming a more and more essential part of any application, where the user is able to upload their photo, their CV, or a video showcasing a project..."
---

# File Upload Cheat Sheet

File upload is becoming a more and more essential part of any application, where the user is able to upload their photo, their CV, or a video showcasing a project they are working on. The application should be able...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/File_Upload_Cheat_Sheet.md](./references/File_Upload_Cheat_Sheet.md)

## Key Sections

- Introduction
- File Upload Threats
- File Upload Protection
- Java Code Snippets

## Workflow

1. Read the relevant sections of [references/File_Upload_Cheat_Sheet.md](./references/File_Upload_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
