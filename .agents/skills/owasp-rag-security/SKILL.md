---
name: owasp-rag-security
description: "OWASP RAG Security security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening RAG Security controls or fixing related vulnerabilities. Retrieval Augmented Generation (RAG) is now standard architecture for enterprise AI applications. By grounding language model responses in retrieved documents,..."
---

# Retrieval-Augmented Generation (RAG) Security Cheat Sheet

Retrieval Augmented Generation (RAG) is now standard architecture for enterprise AI applications. By grounding language model responses in retrieved documents, RAG reduces hallucination and enables domain-specific...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/RAG_Security_Cheat_Sheet.md](./references/RAG_Security_Cheat_Sheet.md)

## Key Sections

- Introduction
- Implementation Priority
- Section 1: Document Poisoning
- Section 2: Embedding Manipulation
- Section 3: Context Window Attacks
- Section 4: Access Control Inheritance
- Section 5: Source Attribution and Provenance
- Section 6: Chunk Isolation
- Section 7: Index Integrity
- Section 8: Query Injection via Retrieval
- Section 9: Output Validation and Enforcement
- Section 10: Tool Invocation and Agent Safety
- Section 11: Caching Risks
- Section 12: Monitoring and Incident Response

## Workflow

1. Read the relevant sections of [references/RAG_Security_Cheat_Sheet.md](./references/RAG_Security_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
