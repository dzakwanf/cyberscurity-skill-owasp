---
name: owasp-ssh-security
description: "OWASP SSH Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening SSH Security controls or fixing related vulnerabilities. Secure Shell (SSH) provides remote login and file transfer. SSH access often gives full control of a machine. This cheat sheet covers OpenSSH for interactive..."
---

# SSH Security Cheat Sheet

Secure Shell (SSH) provides remote login and file transfer. SSH access often gives full control of a machine. This cheat sheet covers OpenSSH for interactive administration and Git access. Unattended automation needs...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/SSH_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/SSH_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/SSH_Security_Cheat_Sheet.md](./references/SSH_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Key Exchange
- Authentication: User Keys
- Host Keys and Host Verification
- SSH Certificates
- Hardening
- Key Lifecycle

## Workflow

1. Read the relevant sections of [references/SSH_Security_Cheat_Sheet.md](./references/SSH_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
