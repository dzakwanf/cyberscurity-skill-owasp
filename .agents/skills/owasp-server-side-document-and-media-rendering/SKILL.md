---
name: owasp-server-side-document-and-media-rendering
description: "OWASP Server Side Document and Media Rendering security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Server Side Document and Media Rendering controls or fixing related vulnerabilities. Many applications turn user-influenced content into another format on the server: HTML invoices into..."
---

# Server-Side Document and Media Rendering Cheat Sheet

Many applications turn user-influenced content into another format on the server: HTML invoices into PDF, uploads into thumbnails, videos into previews, office documents into PDF. The engines that do this, such as...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md](./references/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md)

## Key Sections

- Introduction
- Threats
- Controls for Every Renderer
- Engine Notes

## Workflow

1. Read the relevant sections of [references/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md](./references/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
