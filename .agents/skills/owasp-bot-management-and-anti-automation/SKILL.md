---
name: owasp-bot-management-and-anti-automation
description: "OWASP Bot Management and Anti-Automation security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Bot Management and Anti-Automation controls or fixing related vulnerabilities. Modern web applications face a continuous stream of automated traffic that is not a Distributed Denial of Service..."
---

# Bot Management and Anti-Automation Cheat Sheet

Modern web applications face a continuous stream of automated traffic that is not a Distributed Denial of Service event but is still abusive: credential stuffing, content scraping, inventory hoarding (scalping), fake...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Bot_Management_and_Anti-Automation_Cheat_Sheet.md](./references/Bot_Management_and_Anti-Automation_Cheat_Sheet.md)

## Key Sections

- Introduction
- Common Threats and Risks
- Threat Modeling Before Controls
- Layered Defense Architecture
- Rate Limiting and Quotas
- Device and Network Fingerprinting (Privacy-Aware)
- CAPTCHA and Its Modern Alternatives
- Honeypots and Tarpits
- Defending Specific Flows
- Response Strategy: Don't Always Block
- Logging and Monitoring
- Privacy and Compliance
- Anti-Patterns to Avoid
- Checklist

## Workflow

1. Read the relevant sections of [references/Bot_Management_and_Anti-Automation_Cheat_Sheet.md](./references/Bot_Management_and_Anti-Automation_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
