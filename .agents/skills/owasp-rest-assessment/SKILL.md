---
name: owasp-rest-assessment
description: "OWASP REST Assessment security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening REST Assessment controls or fixing related vulnerabilities. Web Services are an implementation of web technology used for machine to machine communication. As such they are used for Inter application communication,..."
---

# REST Assessment Cheat Sheet

Web Services are an implementation of web technology used for machine to machine communication. As such they are used for Inter application communication, Web 2.0 and Mashups and by desktop and mobile applications to...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/REST_Assessment_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/REST_Assessment_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/REST_Assessment_Cheat_Sheet.md](./references/REST_Assessment_Cheat_Sheet.md)

## Key Sections

- About RESTful Web Services
- Key relevant properties of RESTful web services
- The challenge of security testing RESTful web services
- How to pentest a RESTful web service
- Assessing OpenAPI and Swagger-Based REST APIs
- JWT and OAuth2 Assessment
- Broken Object Level Authorization (BOLA)
- Mass Assignment in JSON APIs
- Rate Limiting and Throttling Assessment
- Related Resources

## Workflow

1. Read the relevant sections of [references/REST_Assessment_Cheat_Sheet.md](./references/REST_Assessment_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
