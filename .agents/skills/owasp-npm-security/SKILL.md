---
name: owasp-npm-security
description: "OWASP NPM Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening NPM Security controls or fixing related vulnerabilities. The following cheatsheet covers several npm security best practices and productivity tips, useful for JavaScript and Node.js developers. This list was..."
---

# NPM Security best practices

The following cheatsheet covers several npm security best practices and productivity tips, useful for JavaScript and Node.js developers. This list was originally based on the 10 npm security best practices from the...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/NPM_Security_Cheat_Sheet.md](./references/NPM_Security_Cheat_Sheet.md)

## Key Sections

- 1) Avoid publishing secrets to the npm registry
- 2) Enforce the lockfile
- 3) Minimize attack surfaces by ignoring run-scripts
- 4) Assess npm project health
- 5) Audit for vulnerabilities in open source dependencies
- 6) Artifact governance and supply chain protections
- 7) Responsibly disclose security vulnerabilities
- 8) Enable 2FA
- Additional Security Resources
- 9) Minimize npm Access Token Use
- 10) Understanding typosquatting and slopsquatting attacks
- 11) Use trusted publishers for secure package publishing
- 12) Prevent dependency confusion attacks
- 13) Verify documentation examples before copying into production

## Workflow

1. Read the relevant sections of [references/NPM_Security_Cheat_Sheet.md](./references/NPM_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
