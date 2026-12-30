---
name: owasp-http-request-smuggling-prevention
description: "OWASP HTTP Request Smuggling Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening HTTP Request Smuggling Prevention controls or fixing related vulnerabilities. Most applications sit behind at least one front-end component, such as a CDN, load balancer, reverse proxy, or web..."
---

# HTTP Request Smuggling Prevention Cheat Sheet

Most applications sit behind at least one front-end component, such as a CDN, load balancer, reverse proxy, or web application firewall (WAF), that forwards requests to a back-end server over shared, reused...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md](./references/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- How Desync Happens
- Prevention
- What These Controls Do Not Cover
- Testing

## Workflow

1. Read the relevant sections of [references/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md](./references/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
