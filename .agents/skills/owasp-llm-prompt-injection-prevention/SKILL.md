---
name: owasp-llm-prompt-injection-prevention
description: "OWASP LLM Prompt Injection Prevention security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening LLM Prompt Injection Prevention controls or fixing related vulnerabilities. Prompt injection is a vulnerability in Large Language Model (LLM) applications that allows attackers to manipulate the..."
---

# LLM Prompt Injection Prevention Cheat Sheet

Prompt injection is a vulnerability in Large Language Model (LLM) applications that allows attackers to manipulate the model's behavior by injecting malicious input that changes its intended output. Unlike...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md](./references/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md)

## Key Sections

- Introduction
- Anatomy of Prompt Injection Vulnerabilities
- Common Attack Types
- Primary Defenses
- Additional Defenses
- Secure Implementation Pipeline
- Framework-Specific Implementations
- Smoke-Testing Your Defenses
- Best Practices Checklist

## Workflow

1. Read the relevant sections of [references/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md](./references/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
