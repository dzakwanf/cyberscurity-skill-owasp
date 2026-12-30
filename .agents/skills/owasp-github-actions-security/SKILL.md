---
name: owasp-github-actions-security
description: "OWASP GitHub Actions Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening GitHub Actions Security controls or fixing related vulnerabilities. This cheat sheet provides guidance on securing GitHub Actions workflows, primarily for public GitHub repositories. The main goal is to..."
---

# GitHub Actions Security Cheat Sheet

This cheat sheet provides guidance on securing GitHub Actions workflows, primarily for public GitHub repositories. The main goal is to prevent attacker-controlled code execution, which may lead to the following outcomes.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/GitHub_Actions_Security_Cheat_Sheet.md](./references/GitHub_Actions_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Treat your CI/CD pipeline as a critical production code
- Assume failure and have an incident response plan in place
- Enable static analysis for GitHub Actions workflows
- Harden repository settings
- Restrict egress traffic from GitHub-hosted runners
- Use self-hosted runners with extra caution
- Segregate runners using runner groups and labels
- Maintain curated shared workflows and actions
- Prevent artifact poisoning
- Be careful with AI assistant running in CI/CD pipeline
- Write Secure GitHub Workflows

## Workflow

1. Read the relevant sections of [references/GitHub_Actions_Security_Cheat_Sheet.md](./references/GitHub_Actions_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
