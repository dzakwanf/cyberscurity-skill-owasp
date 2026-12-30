<div align="center">

# Antigravity Security & Writing Skills

**An unofficial collection of [Antigravity](https://antigravity.google) skills for application security reviews, vulnerability remediation, and technical documentation.**

[![Antigravity Skills](https://img.shields.io/badge/Antigravity_Skills-140-2563EB?style=for-the-badge)](./.agents/skills)
[![Cheat Sheet Topics](https://img.shields.io/badge/Topics_Covered-146-0F172A?style=for-the-badge)](./.agents/skills/owasp-cheatsheets/references/catalog.md)
[![Google Tech Writing](https://img.shields.io/badge/Writing_Guide-Included-34A853?style=for-the-badge)](./.agents/skills/google-tech-writing/SKILL.md)
[![Installer](https://img.shields.io/badge/Installer-Bash_One--Liner-4B5563?style=for-the-badge&logo=gnubash&logoColor=white)](./install.sh)

</div>

> **Disclaimer:** This is an independent, unofficial repository. It is not affiliated with, endorsed by, or maintained by OWASP or Google.

---

## Audience & Scope

This repository is built for software engineers, security engineers, and technical contributors who use Antigravity.

It bundles three skill packages:

- **138 standalone OWASP skills** — one skill per topic from the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) (*Open Worldwide Application Security Project*), each containing a `SKILL.md` and a local Markdown reference.
- **1 master skill (`owasp-cheatsheets`)** — a single lightweight entry point with all 146 cheat sheets, security standard indexes, a local search script, and a sync script.
- **1 technical writing skill (`google-tech-writing`)** — distilled guidance from [Google Developers Technical Writing](https://developers.google.com/tech-writing) for documentation, error messages, code samples, and accessibility.

This repository does **not** include Model Context Protocol (MCP) servers or lifecycle hooks.

## Prerequisites

- **Bash** to run [`install.sh`](./install.sh).
- **curl and tar** for remote one-liner installs without cloning.
- **Python 3** (optional) for local search, upstream sync, and skill regeneration.

## Quick Start

### One-Liner Install (Recommended)

Install the compact **master skill** globally into `~/.gemini/config/skills/` to keep your agent's context window light:

```bash
curl -fsSL "https://raw.githubusercontent.com/dzakwanf/cyberscurity-skill-owasp/main/install.sh" | bash -s -- --master-only
```

Install specific skills into a project's `.agents/skills/` directory:

```bash
curl -fsSL "https://raw.githubusercontent.com/dzakwanf/cyberscurity-skill-owasp/main/install.sh" | bash -s -- \
  --project /path/to/my-app \
  --only authorization,sql-injection-prevention,docker-security,google-tech-writing
```

Install all 140 skills globally:

```bash
curl -fsSL "https://raw.githubusercontent.com/dzakwanf/cyberscurity-skill-owasp/main/install.sh" | bash
```

### Local Clone Install

```bash
git clone https://github.com/dzakwanf/cyberscurity-skill-owasp.git
cd cyberscurity-skill-owasp
chmod +x install.sh

./install.sh --master-only
```

> **Note:** Antigravity automatically discovers skills from `~/.gemini/config/skills/` (global) and `<repo>/.agents/skills/` (per project).

## Usage & Example Prompts

Antigravity uses **progressive disclosure**: it reads each skill's name and description first, then loads the full `SKILL.md` and `references/` files only when relevant.

Trigger skills in two ways:

- **Automatic** — describe a task that matches the skill's domain.
- **Explicit** — mention the skill name directly in your prompt.

| Goal | Skill(s) | Example Prompt |
| :--- | :--- | :--- |
| General security audit | `owasp-cheatsheets` | `Audit src/auth/login.ts using the owasp-cheatsheets skill and suggest fixes.` |
| Access control & SQL review | `owasp-authorization`, `owasp-sql-injection-prevention` | `Review POST /api/users with owasp-authorization and owasp-sql-injection-prevention.` |
| Dockerfile security audit | `owasp-docker-security` | `Audit this Dockerfile with owasp-docker-security and harden any issues.` |
| Docker Compose hardening | `owasp-docker-security` | `Review docker-compose.yml with owasp-docker-security for non-root users, read-only filesystems, and secrets.` |
| Production Node.js container | `owasp-docker-security`, `owasp-nodejs-docker` | `Create a secure multi-stage Dockerfile for this Node.js app using owasp-docker-security and owasp-nodejs-docker.` |
| Kubernetes manifests review | `owasp-kubernetes-security` | `Check the manifests in k8s/ against owasp-kubernetes-security.` |
| Docs & error message polish | `google-tech-writing` | `Use google-tech-writing to improve README.md and the error messages in src/api/errors.ts.` |

## Installer Reference (`install.sh`)

| Flag | Behavior |
| :--- | :--- |
| `--global` | Install to `~/.gemini/config/skills/` *(default)*. |
| `--project [DIR]` | Install to `<DIR>/.agents/skills/` *(default: current directory)*. |
| `--target <DIR>` | Install to a custom directory. |
| `--all` | Install every available skill *(default)*. |
| `--master-only` | Install only the compact `owasp-cheatsheets` master skill. |
| `--only <a,b,c>` | Install comma-separated skills (`owasp-` prefix optional). |
| `--list` | List all available skills and exit. |
| `--force` | Overwrite existing skill directories. |
| `--dry-run` | Preview changes without modifying any files. |
| `--uninstall` | Remove installed `owasp-*` skills (or skills listed in `--only`). |
| `-h`, `--help` | Show usage information. |

Common examples:

```bash
./install.sh --list
./install.sh --dry-run --only owasp-docker-security,owasp-kubernetes-security
./install.sh --force --global
./install.sh --uninstall --global
./install.sh --uninstall --project /path/to/my-app --only google-tech-writing
```

## Local Search & Standards Indexes

Search across all 146 cheat sheets without loading them into context:

```bash
python3 .agents/skills/owasp-cheatsheets/scripts/search_cheatsheets.py "sql injection" --top 5
```

The master skill includes cross-referenced indexes for major OWASP standards:

- **OWASP Top 10** (`IndexTopTen.md`)
- **Application Security Verification Standard (ASVS)** (`IndexASVS.md`)
- **Mobile Application Security Verification Standard (MASVS)** (`IndexMASVS.md`)
- **OWASP Proactive Controls** (`IndexProactiveControls.md`)

## Repository Structure

| Path | Description |
| :--- | :--- |
| `install.sh` | Seamless Bash installer for global, project, and selective installs. |
| `README.md` | Primary documentation and skill catalog. |
| `.agents/skills/owasp-cheatsheets/` | Master skill with 146 cheat sheets, standard indexes, and Python helpers. |
| `.agents/skills/owasp-<topic>/` | Standalone per-topic OWASP skill (`SKILL.md` + `references/`). |
| `.agents/skills/google-tech-writing/` | Google Developers Technical Writing skill with 4 reference guides. |

## Sync & Regenerate

Pull the latest upstream files from `OWASP/CheatSheetSeries` and rebuild all 138 standalone skills:

```bash
python3 .agents/skills/owasp-cheatsheets/scripts/sync_cheatsheets.py
python3 .agents/skills/owasp-cheatsheets/scripts/generate_section_skills.py
```

Running `generate_section_skills.py` refreshes only the catalog table below and preserves the rest of this README.

## Additional Skills

| Skill | Source | Topics Covered | Documentation |
| :--- | :--- | :--- | :--- |
| `google-tech-writing` | [Google Developers Technical Writing](https://developers.google.com/tech-writing) | Technical Writing One, Technical Writing Two, Writing Helpful Error Messages, and Tech Writing for Accessibility. | [Open google-tech-writing guide](./.agents/skills/google-tech-writing/SKILL.md) |

Install `google-tech-writing` on its own:

```bash
./install.sh --only google-tech-writing
```

## OWASP Per-Topic Skill Catalog (138)

<details>
<summary><strong>Click to expand all 138 standalone OWASP skills</strong></summary>

<br>

<!-- SKILLS_TABLE_START -->
| # | Section | Skill Name | SKILL.md | Official |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Authorization | `owasp-authorization` | [SKILL.md](./.agents/skills/owasp-authorization/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| 2 | Authorization Decisions And Output Handling | `owasp-authorization-decisions-and-output-handling` | [SKILL.md](./.agents/skills/owasp-authorization-decisions-and-output-handling/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.html) |
| 3 | Authorization Patterns | `owasp-authorization-patterns` | [SKILL.md](./.agents/skills/owasp-authorization-patterns/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Patterns_Cheat_Sheet.html) |
| 4 | Authorization Policy And Data Distribution | `owasp-authorization-policy-and-data-distribution` | [SKILL.md](./.agents/skills/owasp-authorization-policy-and-data-distribution/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Policy_And_Data_Distribution_Cheat_Sheet.html) |
| 5 | Authorization Regression Testing | `owasp-authorization-regression-testing` | [SKILL.md](./.agents/skills/owasp-authorization-regression-testing/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Regression_Testing_Cheat_Sheet.html) |
| 6 | Authorization Testing Automation | `owasp-authorization-testing-automation` | [SKILL.md](./.agents/skills/owasp-authorization-testing-automation/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html) |
| 7 | Automotive Security | `owasp-automotive-security` | [SKILL.md](./.agents/skills/owasp-automotive-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Automotive_Security_Cheat_Sheet.html) |
| 8 | Bean Validation | `owasp-bean-validation` | [SKILL.md](./.agents/skills/owasp-bean-validation/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Bean_Validation_Cheat_Sheet.html) |
| 9 | Bot Management and Anti-Automation | `owasp-bot-management-and-anti-automation` | [SKILL.md](./.agents/skills/owasp-bot-management-and-anti-automation/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html) |
| 10 | Browser Extension Vulnerabilities | `owasp-browser-extension-vulnerabilities` | [SKILL.md](./.agents/skills/owasp-browser-extension-vulnerabilities/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Browser_Extension_Vulnerabilities_Cheat_Sheet.html) |
| 11 | Business Logic Security | `owasp-business-logic-security` | [SKILL.md](./.agents/skills/owasp-business-logic-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html) |
| 12 | C-Based Toolchain Hardening | `owasp-c-based-toolchain-hardening` | [SKILL.md](./.agents/skills/owasp-c-based-toolchain-hardening/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.html) |
| 13 | CI CD Security | `owasp-ci-cd-security` | [SKILL.md](./.agents/skills/owasp-ci-cd-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) |
| 14 | CORS Security | `owasp-cors-security` | [SKILL.md](./.agents/skills/owasp-cors-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/CORS_Security_Cheat_Sheet.html) |
| 15 | Choosing and Using Security Questions | `owasp-choosing-and-using-security-questions` | [SKILL.md](./.agents/skills/owasp-choosing-and-using-security-questions/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Choosing_and_Using_Security_Questions_Cheat_Sheet.html) |
| 16 | Clickjacking Defense | `owasp-clickjacking-defense` | [SKILL.md](./.agents/skills/owasp-clickjacking-defense/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html) |
| 17 | Cloud Secrets Management | `owasp-cloud-secrets-management` | [SKILL.md](./.agents/skills/owasp-cloud-secrets-management/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Cloud_Secrets_Management_Cheat_Sheet.html) |
| 18 | Content Security Policy | `owasp-content-security-policy` | [SKILL.md](./.agents/skills/owasp-content-security-policy/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) |
| 19 | Cookie Theft Mitigation | `owasp-cookie-theft-mitigation` | [SKILL.md](./.agents/skills/owasp-cookie-theft-mitigation/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Cookie_Theft_Mitigation_Cheat_Sheet.html) |
| 20 | Credential Stuffing Prevention | `owasp-credential-stuffing-prevention` | [SKILL.md](./.agents/skills/owasp-credential-stuffing-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html) |
| 21 | Cross-Site Request Forgery Prevention | `owasp-cross-site-request-forgery-prevention` | [SKILL.md](./.agents/skills/owasp-cross-site-request-forgery-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) |
| 22 | Cross Site Scripting Prevention | `owasp-cross-site-scripting-prevention` | [SKILL.md](./.agents/skills/owasp-cross-site-scripting-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) |
| 23 | Cryptographic Storage | `owasp-cryptographic-storage` | [SKILL.md](./.agents/skills/owasp-cryptographic-storage/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) |
| 24 | DOM Clobbering Prevention | `owasp-dom-clobbering-prevention` | [SKILL.md](./.agents/skills/owasp-dom-clobbering-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.html) |
| 25 | DOM based XSS Prevention | `owasp-dom-based-xss-prevention` | [SKILL.md](./.agents/skills/owasp-dom-based-xss-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html) |
| 26 | Database Security | `owasp-database-security` | [SKILL.md](./.agents/skills/owasp-database-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) |
| 27 | Denial of Service | `owasp-denial-of-service` | [SKILL.md](./.agents/skills/owasp-denial-of-service/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html) |
| 28 | Dependency Graph SBOM | `owasp-dependency-graph-sbom` | [SKILL.md](./.agents/skills/owasp-dependency-graph-sbom/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.html) |
| 29 | Deserialization | `owasp-deserialization` | [SKILL.md](./.agents/skills/owasp-deserialization/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html) |
| 30 | Django REST Framework | `owasp-django-rest-framework` | [SKILL.md](./.agents/skills/owasp-django-rest-framework/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Django_REST_Framework_Cheat_Sheet.html) |
| 31 | Django Security | `owasp-django-security` | [SKILL.md](./.agents/skills/owasp-django-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Django_Security_Cheat_Sheet.html) |
| 32 | Docker Security | `owasp-docker-security` | [SKILL.md](./.agents/skills/owasp-docker-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) |
| 33 | DotNet Security | `owasp-dotnet-security` | [SKILL.md](./.agents/skills/owasp-dotnet-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/DotNet_Security_Cheat_Sheet.html) |
| 34 | Drone Security | `owasp-drone-security` | [SKILL.md](./.agents/skills/owasp-drone-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Drone_Security_Cheat_Sheet.html) |
| 35 | Email Validation and Verification | `owasp-email-validation-and-verification` | [SKILL.md](./.agents/skills/owasp-email-validation-and-verification/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.html) |
| 36 | Error Handling | `owasp-error-handling` | [SKILL.md](./.agents/skills/owasp-error-handling/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) |
| 37 | FastAPI Security | `owasp-fastapi-security` | [SKILL.md](./.agents/skills/owasp-fastapi-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/FastAPI_Security_Cheat_Sheet.html) |
| 38 | File Upload | `owasp-file-upload` | [SKILL.md](./.agents/skills/owasp-file-upload/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) |
| 39 | Forgot Password | `owasp-forgot-password` | [SKILL.md](./.agents/skills/owasp-forgot-password/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) |
| 40 | GitHub Actions Security | `owasp-github-actions-security` | [SKILL.md](./.agents/skills/owasp-github-actions-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.html) |
| 41 | GraphQL | `owasp-graphql` | [SKILL.md](./.agents/skills/owasp-graphql/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html) |
| 42 | HTML5 Security | `owasp-html5-security` | [SKILL.md](./.agents/skills/owasp-html5-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html) |
| 43 | HTTP Headers | `owasp-http-headers` | [SKILL.md](./.agents/skills/owasp-http-headers/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) |
| 44 | HTTP Request Smuggling Prevention | `owasp-http-request-smuggling-prevention` | [SKILL.md](./.agents/skills/owasp-http-request-smuggling-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Request_Smuggling_Prevention_Cheat_Sheet.html) |
| 45 | HTTP Strict Transport Security | `owasp-http-strict-transport-security` | [SKILL.md](./.agents/skills/owasp-http-strict-transport-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html) |
| 46 | Identity Propagation Patterns | `owasp-identity-propagation-patterns` | [SKILL.md](./.agents/skills/owasp-identity-propagation-patterns/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.html) |
| 47 | Infrastructure as Code Security | `owasp-infrastructure-as-code-security` | [SKILL.md](./.agents/skills/owasp-infrastructure-as-code-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html) |
| 48 | Injection Prevention | `owasp-injection-prevention` | [SKILL.md](./.agents/skills/owasp-injection-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html) |
| 49 | Injection Prevention in Java | `owasp-injection-prevention-in-java` | [SKILL.md](./.agents/skills/owasp-injection-prevention-in-java/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_in_Java_Cheat_Sheet.html) |
| 50 | Input Validation | `owasp-input-validation` | [SKILL.md](./.agents/skills/owasp-input-validation/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) |
| 51 | Insecure Direct Object Reference Prevention | `owasp-insecure-direct-object-reference-prevention` | [SKILL.md](./.agents/skills/owasp-insecure-direct-object-reference-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html) |
| 52 | JAAS | `owasp-jaas` | [SKILL.md](./.agents/skills/owasp-jaas/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/JAAS_Cheat_Sheet.html) |
| 53 | JSON Web Token | `owasp-json-web-token` | [SKILL.md](./.agents/skills/owasp-json-web-token/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html) |
| 54 | JavaScript and TypeScript Security | `owasp-javascript-and-typescript-security` | [SKILL.md](./.agents/skills/owasp-javascript-and-typescript-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.html) |
| 55 | Java Security | `owasp-java-security` | [SKILL.md](./.agents/skills/owasp-java-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Java_Security_Cheat_Sheet.html) |
| 56 | Key Management | `owasp-key-management` | [SKILL.md](./.agents/skills/owasp-key-management/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html) |
| 57 | Kubernetes Security | `owasp-kubernetes-security` | [SKILL.md](./.agents/skills/owasp-kubernetes-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Kubernetes_Security_Cheat_Sheet.html) |
| 58 | LDAP Injection Prevention | `owasp-ldap-injection-prevention` | [SKILL.md](./.agents/skills/owasp-ldap-injection-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.html) |
| 59 | LLM Prompt Injection Prevention | `owasp-llm-prompt-injection-prevention` | [SKILL.md](./.agents/skills/owasp-llm-prompt-injection-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) |
| 60 | Laravel | `owasp-laravel` | [SKILL.md](./.agents/skills/owasp-laravel/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Laravel_Cheat_Sheet.html) |
| 61 | Legacy Application Management | `owasp-legacy-application-management` | [SKILL.md](./.agents/skills/owasp-legacy-application-management/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Legacy_Application_Management_Cheat_Sheet.html) |
| 62 | Logging | `owasp-logging` | [SKILL.md](./.agents/skills/owasp-logging/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) |
| 63 | Logging Vocabulary | `owasp-logging-vocabulary` | [SKILL.md](./.agents/skills/owasp-logging-vocabulary/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html) |
| 64 | MCP Security | `owasp-mcp-security` | [SKILL.md](./.agents/skills/owasp-mcp-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) |
| 65 | Mass Assignment | `owasp-mass-assignment` | [SKILL.md](./.agents/skills/owasp-mass-assignment/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html) |
| 66 | Micro Frontend Security | `owasp-micro-frontend-security` | [SKILL.md](./.agents/skills/owasp-micro-frontend-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Micro_Frontend_Security_Cheat_Sheet.html) |
| 67 | Microservices Security | `owasp-microservices-security` | [SKILL.md](./.agents/skills/owasp-microservices-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Microservices_Security_Cheat_Sheet.html) |
| 68 | Microservices based Security Arch Doc | `owasp-microservices-based-security-arch-doc` | [SKILL.md](./.agents/skills/owasp-microservices-based-security-arch-doc/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Microservices_based_Security_Arch_Doc_Cheat_Sheet.html) |
| 69 | Mobile Application Security | `owasp-mobile-application-security` | [SKILL.md](./.agents/skills/owasp-mobile-application-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Mobile_Application_Security_Cheat_Sheet.html) |
| 70 | Multi Tenant Security | `owasp-multi-tenant-security` | [SKILL.md](./.agents/skills/owasp-multi-tenant-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) |
| 71 | Multifactor Authentication | `owasp-multifactor-authentication` | [SKILL.md](./.agents/skills/owasp-multifactor-authentication/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) |
| 72 | NPM Security | `owasp-npm-security` | [SKILL.md](./.agents/skills/owasp-npm-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html) |
| 73 | Network Segmentation | `owasp-network-segmentation` | [SKILL.md](./.agents/skills/owasp-network-segmentation/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Network_Segmentation_Cheat_Sheet.html) |
| 74 | Nextjs Security | `owasp-nextjs-security` | [SKILL.md](./.agents/skills/owasp-nextjs-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Nextjs_Security_Cheat_Sheet.html) |
| 75 | NoSQL Security | `owasp-nosql-security` | [SKILL.md](./.agents/skills/owasp-nosql-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html) |
| 76 | NodeJS Docker | `owasp-nodejs-docker` | [SKILL.md](./.agents/skills/owasp-nodejs-docker/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/NodeJS_Docker_Cheat_Sheet.html) |
| 77 | Nodejs Security | `owasp-nodejs-security` | [SKILL.md](./.agents/skills/owasp-nodejs-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Nodejs_Security_Cheat_Sheet.html) |
| 78 | OAuth2 | `owasp-oauth2` | [SKILL.md](./.agents/skills/owasp-oauth2/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html) |
| 79 | OS Command Injection Defense | `owasp-os-command-injection-defense` | [SKILL.md](./.agents/skills/owasp-os-command-injection-defense/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html) |
| 80 | Observability and Telemetry Pipeline Security | `owasp-observability-and-telemetry-pipeline-security` | [SKILL.md](./.agents/skills/owasp-observability-and-telemetry-pipeline-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Observability_and_Telemetry_Pipeline_Security_Cheat_Sheet.html) |
| 81 | PHP Configuration | `owasp-php-configuration` | [SKILL.md](./.agents/skills/owasp-php-configuration/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/PHP_Configuration_Cheat_Sheet.html) |
| 82 | Passkey Security | `owasp-passkey-security` | [SKILL.md](./.agents/skills/owasp-passkey-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html) |
| 83 | Password Storage | `owasp-password-storage` | [SKILL.md](./.agents/skills/owasp-password-storage/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) |
| 84 | Path Traversal Prevention | `owasp-path-traversal-prevention` | [SKILL.md](./.agents/skills/owasp-path-traversal-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html) |
| 85 | Pinning | `owasp-pinning` | [SKILL.md](./.agents/skills/owasp-pinning/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Pinning_Cheat_Sheet.html) |
| 86 | Post Quantum Cryptography | `owasp-post-quantum-cryptography` | [SKILL.md](./.agents/skills/owasp-post-quantum-cryptography/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html) |
| 87 | Prototype Pollution Prevention | `owasp-prototype-pollution-prevention` | [SKILL.md](./.agents/skills/owasp-prototype-pollution-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html) |
| 88 | Query Parameterization | `owasp-query-parameterization` | [SKILL.md](./.agents/skills/owasp-query-parameterization/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html) |
| 89 | RAG Security | `owasp-rag-security` | [SKILL.md](./.agents/skills/owasp-rag-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) |
| 90 | REST Assessment | `owasp-rest-assessment` | [SKILL.md](./.agents/skills/owasp-rest-assessment/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/REST_Assessment_Cheat_Sheet.html) |
| 91 | REST Security | `owasp-rest-security` | [SKILL.md](./.agents/skills/owasp-rest-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) |
| 92 | React Security | `owasp-react-security` | [SKILL.md](./.agents/skills/owasp-react-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/React_Security_Cheat_Sheet.html) |
| 93 | Ruby on Rails | `owasp-ruby-on-rails` | [SKILL.md](./.agents/skills/owasp-ruby-on-rails/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Ruby_on_Rails_Cheat_Sheet.html) |
| 94 | SAML Security | `owasp-saml-security` | [SKILL.md](./.agents/skills/owasp-saml-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html) |
| 95 | SQL Injection Prevention | `owasp-sql-injection-prevention` | [SKILL.md](./.agents/skills/owasp-sql-injection-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) |
| 96 | SSH Security | `owasp-ssh-security` | [SKILL.md](./.agents/skills/owasp-ssh-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/SSH_Security_Cheat_Sheet.html) |
| 97 | Secrets Management | `owasp-secrets-management` | [SKILL.md](./.agents/skills/owasp-secrets-management/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| 98 | Secure AI Model Ops | `owasp-secure-ai-model-ops` | [SKILL.md](./.agents/skills/owasp-secure-ai-model-ops/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) |
| 99 | Secure Application Development | `owasp-secure-application-development` | [SKILL.md](./.agents/skills/owasp-secure-application-development/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Application_Development_Cheat_Sheet.html) |
| 100 | Secure Cloud Architecture | `owasp-secure-cloud-architecture` | [SKILL.md](./.agents/skills/owasp-secure-cloud-architecture/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.html) |
| 101 | Secure Code Review | `owasp-secure-code-review` | [SKILL.md](./.agents/skills/owasp-secure-code-review/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html) |
| 102 | Secure Coding with AI | `owasp-secure-coding-with-ai` | [SKILL.md](./.agents/skills/owasp-secure-coding-with-ai/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) |
| 103 | Secure Product Design | `owasp-secure-product-design` | [SKILL.md](./.agents/skills/owasp-secure-product-design/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Product_Design_Cheat_Sheet.html) |
| 104 | Security Terminology | `owasp-security-terminology` | [SKILL.md](./.agents/skills/owasp-security-terminology/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Security_Terminology_Cheat_Sheet.html) |
| 105 | Server Side Document and Media Rendering | `owasp-server-side-document-and-media-rendering` | [SKILL.md](./.agents/skills/owasp-server-side-document-and-media-rendering/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.html) |
| 106 | Server Side Request Forgery Prevention | `owasp-server-side-request-forgery-prevention` | [SKILL.md](./.agents/skills/owasp-server-side-request-forgery-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) |
| 107 | Server Side Template Injection Prevention | `owasp-server-side-template-injection-prevention` | [SKILL.md](./.agents/skills/owasp-server-side-template-injection-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Template_Injection_Prevention_Cheat_Sheet.html) |
| 108 | Serverless FaaS Security | `owasp-serverless-faas-security` | [SKILL.md](./.agents/skills/owasp-serverless-faas-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.html) |
| 109 | Session Management | `owasp-session-management` | [SKILL.md](./.agents/skills/owasp-session-management/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) |
| 110 | Software Supply Chain Security | `owasp-software-supply-chain-security` | [SKILL.md](./.agents/skills/owasp-software-supply-chain-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) |
| 111 | Subdomain Takeover Prevention | `owasp-subdomain-takeover-prevention` | [SKILL.md](./.agents/skills/owasp-subdomain-takeover-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html) |
| 112 | Symfony | `owasp-symfony` | [SKILL.md](./.agents/skills/owasp-symfony/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Symfony_Cheat_Sheet.html) |
| 113 | TLS Cipher String | `owasp-tls-cipher-string` | [SKILL.md](./.agents/skills/owasp-tls-cipher-string/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/TLS_Cipher_String_Cheat_Sheet.html) |
| 114 | Third Party Javascript Management | `owasp-third-party-javascript-management` | [SKILL.md](./.agents/skills/owasp-third-party-javascript-management/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html) |
| 115 | Third Party Payment Gateway Integration | `owasp-third-party-payment-gateway-integration` | [SKILL.md](./.agents/skills/owasp-third-party-payment-gateway-integration/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.html) |
| 116 | Threat Modeling | `owasp-threat-modeling` | [SKILL.md](./.agents/skills/owasp-threat-modeling/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) |
| 117 | Transaction Authorization | `owasp-transaction-authorization` | [SKILL.md](./.agents/skills/owasp-transaction-authorization/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html) |
| 118 | Transport Layer Protection | `owasp-transport-layer-protection` | [SKILL.md](./.agents/skills/owasp-transport-layer-protection/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.html) |
| 119 | Transport Layer Security | `owasp-transport-layer-security` | [SKILL.md](./.agents/skills/owasp-transport-layer-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html) |
| 120 | Unvalidated Redirects and Forwards | `owasp-unvalidated-redirects-and-forwards` | [SKILL.md](./.agents/skills/owasp-unvalidated-redirects-and-forwards/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html) |
| 121 | User Privacy Protection | `owasp-user-privacy-protection` | [SKILL.md](./.agents/skills/owasp-user-privacy-protection/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html) |
| 122 | Verifying Third Party Agent Execution Evidence | `owasp-verifying-third-party-agent-execution-evidence` | [SKILL.md](./.agents/skills/owasp-verifying-third-party-agent-execution-evidence/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) |
| 123 | Virtual Patching | `owasp-virtual-patching` | [SKILL.md](./.agents/skills/owasp-virtual-patching/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html) |
| 124 | Vulnerability Disclosure | `owasp-vulnerability-disclosure` | [SKILL.md](./.agents/skills/owasp-vulnerability-disclosure/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html) |
| 125 | Vulnerable Dependency Management | `owasp-vulnerable-dependency-management` | [SKILL.md](./.agents/skills/owasp-vulnerable-dependency-management/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html) |
| 126 | WebSocket Security | `owasp-websocket-security` | [SKILL.md](./.agents/skills/owasp-websocket-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html) |
| 127 | Web Cache Security | `owasp-web-cache-security` | [SKILL.md](./.agents/skills/owasp-web-cache-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html) |
| 128 | Web Frontend Security | `owasp-web-frontend-security` | [SKILL.md](./.agents/skills/owasp-web-frontend-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html) |
| 129 | Web Service Security | `owasp-web-service-security` | [SKILL.md](./.agents/skills/owasp-web-service-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Web_Service_Security_Cheat_Sheet.html) |
| 130 | Webhook Security | `owasp-webhook-security` | [SKILL.md](./.agents/skills/owasp-webhook-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html) |
| 131 | Workload Identity Federation | `owasp-workload-identity-federation` | [SKILL.md](./.agents/skills/owasp-workload-identity-federation/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.html) |
| 132 | XML External Entity Prevention | `owasp-xml-external-entity-prevention` | [SKILL.md](./.agents/skills/owasp-xml-external-entity-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html) |
| 133 | XML Security | `owasp-xml-security` | [SKILL.md](./.agents/skills/owasp-xml-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/XML_Security_Cheat_Sheet.html) |
| 134 | XPath Injection Prevention | `owasp-xpath-injection-prevention` | [SKILL.md](./.agents/skills/owasp-xpath-injection-prevention/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/XPath_Injection_Prevention_Cheat_Sheet.html) |
| 135 | XSS Filter Evasion | `owasp-xss-filter-evasion` | [SKILL.md](./.agents/skills/owasp-xss-filter-evasion/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/XSS_Filter_Evasion_Cheat_Sheet.html) |
| 136 | XS Leaks | `owasp-xs-leaks` | [SKILL.md](./.agents/skills/owasp-xs-leaks/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/XS_Leaks_Cheat_Sheet.html) |
| 137 | Zero Trust Architecture | `owasp-zero-trust-architecture` | [SKILL.md](./.agents/skills/owasp-zero-trust-architecture/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/Zero_Trust_Architecture_Cheat_Sheet.html) |
| 138 | gRPC Security | `owasp-grpc-security` | [SKILL.md](./.agents/skills/owasp-grpc-security/SKILL.md) | [web](https://cheatsheetseries.owasp.org/cheatsheets/gRPC_Security_Cheat_Sheet.html) |
<!-- SKILLS_TABLE_END -->

</details>

---

## Attribution & Disclaimer

This repository is an independent community project and is not affiliated with or endorsed by OWASP or Google.

- **OWASP Cheat Sheet Series**: Reference material sourced from [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) ([cheatsheetseries.owasp.org](https://cheatsheetseries.owasp.org/)).
- **Google Technical Writing**: Reference material distilled from [Google Developers Technical Writing](https://developers.google.com/tech-writing).
