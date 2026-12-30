#!/usr/bin/env python3
"""Sync OWASP Cheat Sheet Series markdown files and indexes into references/.

Downloads the official OWASP/CheatSheetSeries repository tarball (single HTTP
request, no GitHub API rate limit) and extracts:
  - cheatsheets/*.md -> references/cheatsheets/
  - Index*.md        -> references/
  - Generated references/catalog.md (compact searchable table of all sheets)
"""

from __future__ import annotations

import io
import re
import shutil
import sys
import tarfile
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

TARBALL_URL = "https://github.com/OWASP/CheatSheetSeries/archive/refs/heads/master.tar.gz"
WEB_BASE_URL = "https://cheatsheetseries.owasp.org/cheatsheets"

INDEX_FILES = (
    "Index.md",
    "IndexTopTen.md",
    "IndexASVS.md",
    "IndexMASVS.md",
    "IndexProactiveControls.md",
)

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
REFERENCES_DIR = SKILL_ROOT / "references"
CHEATSHEETS_DIR = REFERENCES_DIR / "cheatsheets"


def _extract_title(md_path: Path) -> str:
    """Return the first H1 heading from a cheat sheet, or derive from filename."""
    try:
        with md_path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                stripped = line.strip()
                if stripped.startswith("# "):
                    return stripped[2:].strip()
    except OSError:
        pass
    stem = md_path.stem.replace("_", " ")
    return stem


def _rewrite_index_links(text: str) -> str:
    """Rewrite cheatsheets/<Name>.md links so they remain valid relative to references/."""
    # Convert web URLs or raw repo links to local relative paths when matching a file.
    pattern = re.compile(r"https://cheatsheetseries\.owasp\.org/cheatsheets/([A-Za-z0-9_\-]+)\.html")
    return pattern.sub(lambda m: f"./cheatsheets/{m.group(1)}.md", text)


def _generate_catalog(sheet_files: list[Path]) -> str:
    """Generate a compact markdown catalog listing every cheat sheet."""
    synced_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# OWASP Cheat Sheet Series Catalog",
        "",
        f"Synced from `OWASP/CheatSheetSeries` on {synced_at} ({len(sheet_files)} cheat sheets).",
        "",
        "| Cheat Sheet | Local File | Official Page |",
        "| :--- | :--- | :--- |",
    ]
    for path in sheet_files:
        title = _extract_title(path).replace("|", "\\|")
        html_name = path.stem + ".html"
        lines.append(
            f"| {title} | [`{path.name}`](./cheatsheets/{path.name}) "
            f"| [web]({WEB_BASE_URL}/{html_name}) |"
        )
    lines.append("")
    return "\n".join(lines)


def sync() -> None:
    print(f"Downloading {TARBALL_URL} ...")
    req = urllib.request.Request(
        TARBALL_URL,
        headers={"User-Agent": "antigravity-owasp-cheatsheets-skill/1.0"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    print(f"Downloaded {len(data):,} bytes.")

    if CHEATSHEETS_DIR.exists():
        shutil.rmtree(CHEATSHEETS_DIR)
    CHEATSHEETS_DIR.mkdir(parents=True, exist_ok=True)

    extracted_sheets = 0
    extracted_indexes = 0

    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for member in tf.getmembers():
            if not member.isfile():
                continue
            parts = Path(member.name).parts
            if len(parts) < 2:
                continue
            rel = Path(*parts[1:])

            if len(rel.parts) == 2 and rel.parts[0] == "cheatsheets" and rel.suffix == ".md":
                target = CHEATSHEETS_DIR / rel.name
                extracted = tf.extractfile(member)
                if extracted is not None:
                    target.write_bytes(extracted.read())
                    extracted_sheets += 1
            elif len(rel.parts) == 1 and rel.name in INDEX_FILES:
                target = REFERENCES_DIR / rel.name
                extracted = tf.extractfile(member)
                if extracted is not None:
                    raw = extracted.read().decode("utf-8", errors="replace")
                    target.write_text(_rewrite_index_links(raw), encoding="utf-8")
                    extracted_indexes += 1

    sheet_files = sorted(CHEATSHEETS_DIR.glob("*.md"), key=lambda p: p.name.lower())
    catalog_path = REFERENCES_DIR / "catalog.md"
    catalog_path.write_text(_generate_catalog(sheet_files), encoding="utf-8")

    print(
        f"Synced {extracted_sheets} cheat sheets, {extracted_indexes} index files, "
        f"and generated {catalog_path.relative_to(SKILL_ROOT)}."
    )


if __name__ == "__main__":
    try:
        sync()
    except Exception as exc:
        print(f"ERROR: sync failed: {exc}", file=sys.stderr)
        sys.exit(1)
