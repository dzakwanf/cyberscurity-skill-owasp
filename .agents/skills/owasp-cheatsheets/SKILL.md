---
name: owasp-cheatsheets
description: >-
  Provides authoritative application security guidance from the OWASP Cheat Sheet
  Series (https://cheatsheetseries.owasp.org/). Use this skill when the user asks
  for security code reviews, vulnerability remediation, threat modeling, secure
  architecture design, hardening (auth, authz, sessions, XSS, SQLi, CSRF, SSRF,
  API, GraphQL, Docker, Kubernetes, CI/CD, cloud secrets, crypto, mobile, AI/LLM
  agents), or mapping controls to OWASP Top 10, ASVS, MASVS, or Proactive Controls.
---

# OWASP Cheat Sheet Series Skill

Local, searchable mirror of the official [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) stored in `references/`. Use progressive disclosure: find the relevant cheat sheet first, then read only that specific file rather than loading many files into context.

## Workflow

1. **Locate the right cheat sheet**
   - For broad discovery by standard/framework, read the relevant index:
     - Full catalog (compact table + official URLs): [references/catalog.md](./references/catalog.md)
     - Alphabetical index (with language tags): [references/Index.md](./references/Index.md)
     - OWASP Top 10 mapping: [references/IndexTopTen.md](./references/IndexTopTen.md)
     - ASVS mapping: [references/IndexASVS.md](./references/IndexASVS.md)
     - MASVS mapping: [references/IndexMASVS.md](./references/IndexMASVS.md)
     - Proactive Controls mapping: [references/IndexProactiveControls.md](./references/IndexProactiveControls.md)
   - For keyword lookup across all 146 cheat sheets, run:
     ```bash
     python3 .agents/skills/owasp-cheatsheets/scripts/search_cheatsheets.py "<keywords>" --top 10
     ```
     Add `--titles-only` to match only titles/filenames, or `--list` to list all sheets.

2. **Read only the matched cheat sheet(s)**
   - Open the specific file(s) under `references/cheatsheets/<Name>.md`.
   - Prefer reading targeted sections when a file is long.
   - Watch for sheets marked `DEPRECATED` or `(Historical)` in their title (e.g., `Access_Control_Cheat_Sheet.md` → prefer `Authorization_Cheat_Sheet.md`).

3. **Apply and cite accurately**
   - Ground every recommendation, code fix, and security review finding in the cheat sheet guidance.
   - Prioritize concrete, actionable controls (parameterized queries, context-aware output encoding, least privilege, safe defaults, fail-closed checks).
   - Reference the cheat sheet title and link to its local file or official `https://cheatsheetseries.owasp.org/cheatsheets/<Name>.html` URL.

4. **Verify after applying changes**
   - Re-check affected code/config against the cheat sheet's requirements (e.g., missing flags, edge cases, bypass vectors, unsafe fallbacks).
   - If the project has tests, linters, or security scanners, run them to confirm fixes do not break behavior.

## Quick Routing (Common Topics)

| Domain | Start With |
| :--- | :--- |
| Authentication & Passwords | `Authentication_Cheat_Sheet.md`, `Password_Storage_Cheat_Sheet.md`, `Multifactor_Authentication_Cheat_Sheet.md`, `Forgot_Password_Cheat_Sheet.md` |
| Authorization & Access Control | `Authorization_Cheat_Sheet.md`, `Authorization_Patterns_Cheat_Sheet.md`, `Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md` |
| Sessions, Cookies & Tokens | `Session_Management_Cheat_Sheet.md`, `JSON_Web_Token_Cheat_Sheet.md`, `Cookie_Theft_Mitigation_Cheat_Sheet.md` |
| Injection & Input Handling | `SQL_Injection_Prevention_Cheat_Sheet.md`, `Injection_Prevention_Cheat_Sheet.md`, `Input_Validation_Cheat_Sheet.md`, `OS_Command_Injection_Defense_Cheat_Sheet.md`, `Deserialization_Cheat_Sheet.md` |
| Web / Browser Defenses | `Cross_Site_Scripting_Prevention_Cheat_Sheet.md`, `DOM_based_XSS_Prevention_Cheat_Sheet.md`, `Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md`, `Content_Security_Policy_Cheat_Sheet.md`, `Clickjacking_Defense_Cheat_Sheet.md`, `CORS_Security_Cheat_Sheet.md` |
| Network & Server-Side | `Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md`, `File_Upload_Cheat_Sheet.md`, `HTTP_Headers_Cheat_Sheet.md`, `Transport_Layer_Security_Cheat_Sheet.md` |
| API & Microservices | `REST_Security_Cheat_Sheet.md`, `GraphQL_Cheat_Sheet.md`, `Microservices_Security_Cheat_Sheet.md`, `Webhook_Security_Cheat_Sheet.md` |
| Cryptography & Secrets | `Cryptographic_Storage_Cheat_Sheet.md`, `Key_Management_Cheat_Sheet.md`, `Secrets_Management_Cheat_Sheet.md`, `Cloud_Secrets_Management_Cheat_Sheet.md` |
| Cloud, Containers & CI/CD | `Docker_Security_Cheat_Sheet.md`, `Kubernetes_Security_Cheat_Sheet.md`, `CI_CD_Security_Cheat_Sheet.md`, `Dependency_Graph_SBOM_Cheat_Sheet.md` |
| Logging & Error Handling | `Logging_Cheat_Sheet.md`, `Error_Handling_Cheat_Sheet.md`, `Logging_Vocabulary_Cheat_Sheet.md` |
| AI & LLM Security | `AI_Agent_Security_Cheat_Sheet.md`, `LLM_Prompt_Injection_Prevention_Cheat_Sheet.md` |

## Keeping References Up to Date

Run the sync script whenever the user asks to refresh or update the OWASP cheat sheets:

```bash
python3 .agents/skills/owasp-cheatsheets/scripts/sync_cheatsheets.py
```

The script fetches the official `OWASP/CheatSheetSeries` archive, replaces `references/cheatsheets/`, updates the `Index*.md` files, and regenerates `references/catalog.md`.
