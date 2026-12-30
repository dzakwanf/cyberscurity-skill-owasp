---
name: owasp-mobile-application-security
description: "OWASP Mobile Application Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening Mobile Application Security controls or fixing related vulnerabilities. Mobile application development presents certain security challenges that are unique compared to web applications and other forms..."
---

# Mobile Application Security Cheat Sheet

Mobile application development presents certain security challenges that are unique compared to web applications and other forms of software. This cheat sheet provides guidance on security considerations for mobile...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/Mobile_Application_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Mobile_Application_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/Mobile_Application_Security_Cheat_Sheet.md](./references/Mobile_Application_Security_Cheat_Sheet.md)

## Key Sections

- Architecture & Design
- Authentication & Authorization
- Data Storage & Privacy
- Network Communication
- User Interface
- Code Quality
- Application Integrity
- Testing
- Post-Deployment
- Platform-Specific Guidance
- Advanced Hardware Security & Monitoring

## Workflow

1. Read the relevant sections of [references/Mobile_Application_Security_Cheat_Sheet.md](./references/Mobile_Application_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
