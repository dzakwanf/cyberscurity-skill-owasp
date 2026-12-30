---
name: owasp-kubernetes-security
description: "OWASP Kubernetes Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Kubernetes Security controls or fixing related vulnerabilities. This cheat sheet provides practical security guidance for securing Kubernetes clusters during deployment, configuration, and runtime operations."
---

# Kubernetes Security Cheat Sheet

This cheat sheet provides practical security guidance for securing Kubernetes clusters during deployment, configuration, and runtime operations.

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Kubernetes_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Kubernetes_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Kubernetes_Security_Cheat_Sheet.md](./references/Kubernetes_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Receive Alerts for Security Updates and Reporting Vulnerabilities
- What Is Kubernetes?
- Securing Kubernetes Hosts
- Securing Kubernetes Components
- Kubernetes Security Best Practices: Build Phase
- Kubernetes Security Best Practices: Deploy Phase
- Kubernetes Security Best Practices: Runtime Phase
- Securing a Managed Kubernetes Service on a Cloud Provider
- Supply Chain Security
- Final Thoughts

## Workflow

1. Read the relevant sections of [references/Kubernetes_Security_Cheat_Sheet.md](./references/Kubernetes_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
