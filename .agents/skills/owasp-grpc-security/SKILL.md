---
name: owasp-grpc-security
description: "OWASP gRPC Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening gRPC Security controls or fixing related vulnerabilities. gRPC (gRPC Remote Procedure Call) is a high-performance, language-neutral RPC framework that uses HTTP/2 for transport and Protocol Buffers for serialization...."
---

# gRPC Security Cheat Sheet

gRPC (gRPC Remote Procedure Call) is a high-performance, language-neutral RPC framework that uses HTTP/2 for transport and Protocol Buffers for serialization. While gRPC offers significant performance advantages for...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/gRPC_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/gRPC_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/gRPC_Security_Cheat_Sheet.md](./references/gRPC_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Transport Security
- Authentication and Authorization
- Input Validation and Data Security
- Rate Limiting and Resource Protection
- Error Handling and Information Disclosure
- Service Discovery and Reflection
- Monitoring and Incident Response
- Testing and Validation
- Language-Specific Considerations

## Workflow

1. Read the relevant sections of [references/gRPC_Security_Cheat_Sheet.md](./references/gRPC_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
