---
name: owasp-microservices-security
description: "OWASP Microservices Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Microservices Security controls or fixing related vulnerabilities. The microservice architecture is being increasingly used for designing and implementing application systems in both cloud-based and..."
---

# Microservices Security Cheat Sheet

The microservice architecture is being increasingly used for designing and implementing application systems in both cloud-based and on-premise infrastructures, high-scale applications and services. There are many...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Microservices_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Microservices_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Microservices_Security_Cheat_Sheet.md](./references/Microservices_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Edge-level authorization
- Service-level authorization
- External Entity Identity Propagation
- Service-to-service authentication
- Logging

## Workflow

1. Read the relevant sections of [references/Microservices_Security_Cheat_Sheet.md](./references/Microservices_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
