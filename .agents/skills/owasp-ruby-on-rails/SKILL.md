---
name: owasp-ruby-on-rails
description: "OWASP Ruby on Rails security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Ruby on Rails controls or fixing related vulnerabilities. This Cheatsheet intends to provide quick basic Ruby on Rails security tips for developers. It complements, augments or emphasizes points brought up in the..."
---

# Ruby on Rails Cheat Sheet

This Cheatsheet intends to provide quick basic Ruby on Rails security tips for developers. It complements, augments or emphasizes points brought up in the Rails security guide from rails core.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Ruby_on_Rails_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Ruby_on_Rails_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Ruby_on_Rails_Cheat_Sheet.md](./references/Ruby_on_Rails_Cheat_Sheet.md)

## Key Sections

- Introduction
- Items
- Updating Rails and Having a Process for Updating Dependencies
- Tools

## Workflow

1. Read the relevant sections of [references/Ruby_on_Rails_Cheat_Sheet.md](./references/Ruby_on_Rails_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
