#!/usr/bin/env python3
"""Generate standalone per-section Antigravity skills from OWASP Cheat Sheets.

Each generated skill lives under `.agents/skills/owasp-<slug>/`:
  - SKILL.md
  - references/<Original_Cheat_Sheet>.md

Also generates a workspace-root README.md catalog of all generated skills.
"""

from __future__ import annotations

import pathlib
import re
import shutil
import sys

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
BASE_SKILL_ROOT = SCRIPT_DIR.parent
SKILLS_DIR = BASE_SKILL_ROOT.parent
WORKSPACE_ROOT = SKILLS_DIR.parent.parent
CHEATSHEETS_DIR = BASE_SKILL_ROOT / "references" / "cheatsheets"
WEB_BASE_URL = "https://cheatsheetseries.owasp.org/cheatsheets"

SECTION_NAMES = [
    "Authorization",
    "Authorization Decisions And Output Handling",
    "Authorization Patterns",
    "Authorization Policy And Data Distribution",
    "Authorization Regression Testing",
    "Authorization Testing Automation",
    "Automotive Security",
    "Bean Validation",
    "Bot Management and Anti-Automation",
    "Browser Extension Vulnerabilities",
    "Business Logic Security",
    "C-Based Toolchain Hardening",
    "CI CD Security",
    "CORS Security",
    "Choosing and Using Security Questions",
    "Clickjacking Defense",
    "Cloud Secrets Management",
    "Content Security Policy",
    "Cookie Theft Mitigation",
    "Credential Stuffing Prevention",
    "Cross-Site Request Forgery Prevention",
    "Cross Site Scripting Prevention",
    "Cryptographic Storage",
    "DOM Clobbering Prevention",
    "DOM based XSS Prevention",
    "Database Security",
    "Denial of Service",
    "Dependency Graph SBOM",
    "Deserialization",
    "Django REST Framework",
    "Django Security",
    "Docker Security",
    "DotNet Security",
    "Drone Security",
    "Email Validation and Verification",
    "Error Handling",
    "FastAPI Security",
    "File Upload",
    "Forgot Password",
    "GitHub Actions Security",
    "GraphQL",
    "HTML5 Security",
    "HTTP Headers",
    "HTTP Request Smuggling Prevention",
    "HTTP Strict Transport Security",
    "Identity Propagation Patterns",
    "Infrastructure as Code Security",
    "Injection Prevention",
    "Injection Prevention in Java",
    "Input Validation",
    "Insecure Direct Object Reference Prevention",
    "JAAS",
    "JSON Web Token",
    "JavaScript and TypeScript Security",
    "Java Security",
    "Key Management",
    "Kubernetes Security",
    "LDAP Injection Prevention",
    "LLM Prompt Injection Prevention",
    "Laravel",
    "Legacy Application Management",
    "Logging",
    "Logging Vocabulary",
    "MCP Security",
    "Mass Assignment",
    "Micro Frontend Security",
    "Microservices Security",
    "Microservices based Security Arch Doc",
    "Mobile Application Security",
    "Multi Tenant Security",
    "Multifactor Authentication",
    "NPM Security",
    "Network Segmentation",
    "Nextjs Security",
    "NoSQL Security",
    "NodeJS Docker",
    "Nodejs Security",
    "OAuth2",
    "OS Command Injection Defense",
    "Observability and Telemetry Pipeline Security",
    "PHP Configuration",
    "Passkey Security",
    "Password Storage",
    "Path Traversal Prevention",
    "Pinning",
    "Post Quantum Cryptography",
    "Prototype Pollution Prevention",
    "Query Parameterization",
    "RAG Security",
    "REST Assessment",
    "REST Security",
    "React Security",
    "Ruby on Rails",
    "SAML Security",
    "SQL Injection Prevention",
    "SSH Security",
    "Secrets Management",
    "Secure AI Model Ops",
    "Secure Application Development",
    "Secure Cloud Architecture",
    "Secure Code Review",
    "Secure Coding with AI",
    "Secure Product Design",
    "Security Terminology",
    "Server Side Document and Media Rendering",
    "Server Side Request Forgery Prevention",
    "Server Side Template Injection Prevention",
    "Serverless FaaS Security",
    "Session Management",
    "Software Supply Chain Security",
    "Subdomain Takeover Prevention",
    "Symfony",
    "TLS Cipher String",
    "Third Party Javascript Management",
    "Third Party Payment Gateway Integration",
    "Threat Modeling",
    "Transaction Authorization",
    "Transport Layer Protection",
    "Transport Layer Security",
    "Unvalidated Redirects and Forwards",
    "User Privacy Protection",
    "Verifying Third Party Agent Execution Evidence",
    "Virtual Patching",
    "Vulnerability Disclosure",
    "Vulnerable Dependency Management",
    "WebSocket Security",
    "Web Cache Security",
    "Web Frontend Security",
    "Web Service Security",
    "Webhook Security",
    "Workload Identity Federation",
    "XML External Entity Prevention",
    "XML Security",
    "XPath Injection Prevention",
    "XSS Filter Evasion",
    "XS Leaks",
    "Zero Trust Architecture",
    "gRPC Security",
]


def norm(s: str) -> str:
    s = re.sub(r"_Cheat_Sheet\.md$", "", s, flags=re.I)
    s = s.replace("_", " ").replace("-", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return "owasp-" + s.strip("-")


def strip_md_inline(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[`*_~]+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_sheet(path: pathlib.Path) -> tuple[str, str, list[str]]:
    """Extract (H1 title, first summary paragraph, list of H2 headings)."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    title = path.stem.replace("_", " ")
    headings: list[str] = []
    para_lines: list[str] = []
    in_code = False
    found_title = False
    found_para = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue

        if stripped.startswith("# ") and not found_title:
            title = stripped[2:].strip()
            found_title = True
            continue

        if stripped.startswith("## "):
            heading = strip_md_inline(stripped[3:].strip())
            if heading and heading.lower() not in {"references", "related articles"}:
                headings.append(heading)
            if para_lines and not found_para:
                found_para = True
            continue

        if found_title and not found_para:
            if not stripped:
                if para_lines:
                    found_para = True
                continue
            if (
                stripped.startswith("#")
                or stripped.startswith(">")
                or stripped.startswith("|")
                or stripped.startswith("<!--")
                or stripped.startswith("![")
                or stripped.startswith("<")
                or stripped.startswith("- ")
                or stripped.startswith("* ")
            ):
                if para_lines:
                    found_para = True
                continue
            para_lines.append(stripped)

    summary = strip_md_inline(" ".join(para_lines))
    if len(summary) > 220:
        summary = summary[:217].rsplit(" ", 1)[0] + "..."
    return title, summary, headings[:14]


def yaml_quote(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_skill_md(
    skill_name: str,
    section_name: str,
    title: str,
    summary: str,
    headings: list[str],
    filename: str,
) -> str:
    html_url = f"{WEB_BASE_URL}/{pathlib.Path(filename).stem}.html"
    desc_body = (
        f"OWASP {section_name} security guidance from the official OWASP Cheat Sheet Series. "
        f"Use when designing, reviewing, implementing, or hardening {section_name} controls "
        f"or fixing related vulnerabilities."
    )
    if summary:
        desc_body = f"{desc_body} {summary}"
    # Keep YAML description concise for progressive disclosure.
    if len(desc_body) > 360:
        desc_body = desc_body[:357].rsplit(" ", 1)[0] + "..."

    sections_md = (
        "\n".join(f"- {h}" for h in headings)
        if headings
        else "- Read the full reference guide linked below."
    )

    intro_block = f"\n{summary}\n" if summary else "\n"

    return f"""---
name: {skill_name}
description: {yaml_quote(desc_body)}
---

# {title}
{intro_block}
Official source: [{html_url}]({html_url})

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/{filename}](./references/{filename})

## Key Sections

{sections_md}

## Workflow

1. Read the relevant sections of [references/{filename}](./references/{filename}) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
"""


def main() -> int:
    if not CHEATSHEETS_DIR.is_dir():
        print(f"ERROR: {CHEATSHEETS_DIR} not found. Run sync_cheatsheets.py first.", file=sys.stderr)
        return 1

    norm_to_path = {norm(p.name): p for p in sorted(CHEATSHEETS_DIR.glob("*.md"))}
    missing: list[str] = []
    generated: list[tuple[str, str, str, str]] = []

    for section in SECTION_NAMES:
        key = norm(section)
        src = norm_to_path.get(key)
        if src is None:
            missing.append(section)
            continue

        skill_name = slugify(section)
        skill_dir = SKILLS_DIR / skill_name
        ref_dir = skill_dir / "references"
        ref_dir.mkdir(parents=True, exist_ok=True)

        shutil.copy2(src, ref_dir / src.name)
        title, summary, headings = parse_sheet(src)
        skill_md = build_skill_md(skill_name, section, title, summary, headings, src.name)
        (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")

        html_url = f"{WEB_BASE_URL}/{src.stem}.html"
        generated.append((section, skill_name, f".agents/skills/{skill_name}/SKILL.md", html_url))

    if missing:
        print(f"ERROR: missing cheat sheets for: {missing}", file=sys.stderr)
        return 1

    table_lines = [
        "| # | Section | Skill Name | SKILL.md | Official |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for idx, (section, skill_name, rel_path, html_url) in enumerate(generated, start=1):
        table_lines.append(
            f"| {idx} | {section} | `{skill_name}` | [SKILL.md](./{rel_path}) | [web]({html_url}) |"
        )
    table_block = "\n".join(table_lines)

    readme_path = WORKSPACE_ROOT / "README.md"
    start_marker = "<!-- SKILLS_TABLE_START -->"
    end_marker = "<!-- SKILLS_TABLE_END -->"

    if readme_path.exists():
        existing = readme_path.read_text(encoding="utf-8")
        if start_marker in existing and end_marker in existing:
            before, rest = existing.split(start_marker, 1)
            _, after = rest.split(end_marker, 1)
            updated = f"{before}{start_marker}\n{table_block}\n{end_marker}{after}"
            readme_path.write_text(updated, encoding="utf-8")
            print(f"Generated {len(generated)} standalone per-section skills and refreshed README.md table.")
            return 0

    readme_lines = [
        "# OWASP Cheat Sheet Series — Antigravity Skills",
        "",
        f"Koleksi **{len(generated)} skill Antigravity** per section dari [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/), "
        "ditambah 1 skill master [`owasp-cheatsheets`](./.agents/skills/owasp-cheatsheets/SKILL.md).",
        "",
        start_marker,
        table_block,
        end_marker,
        "",
    ]
    readme_path.write_text("\n".join(readme_lines), encoding="utf-8")
    print(f"Generated {len(generated)} standalone per-section skills and updated README.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
