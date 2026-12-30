---
name: owasp-observability-and-telemetry-pipeline-security
description: "OWASP Observability and Telemetry Pipeline Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Observability and Telemetry Pipeline Security controls or fixing related vulnerabilities. Most services now ship with tracing, metrics and profiling built-in: OpenTelemetry SDKs and..."
---

# Observability and Telemetry Pipeline Security Cheat Sheet

Most services now ship with tracing, metrics and profiling built-in: OpenTelemetry SDKs and Collectors, Prometheus exporters, language debug endpoints and the agents and backends that receive all of it. This pipeline...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Observability_and_Telemetry_Pipeline_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Observability_and_Telemetry_Pipeline_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Observability_and_Telemetry_Pipeline_Security_Cheat_Sheet.md](./references/Observability_and_Telemetry_Pipeline_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Keep Sensitive Data Out of Telemetry
- Lock Down Debug and Metrics Endpoints
- Secure the Collector and the Backends
- Handle Incoming Trace Context at the Edge
- Limit Cardinality and Volume
- Related Cheat Sheets

## Workflow

1. Read the relevant sections of [references/Observability_and_Telemetry_Pipeline_Security_Cheat_Sheet.md](./references/Observability_and_Telemetry_Pipeline_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
