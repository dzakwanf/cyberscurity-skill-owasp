#!/usr/bin/env python3
"""Search local OWASP Cheat Sheet Series markdown files.

Usage:
  python3 scripts/search_cheatsheets.py <query> [--top N] [--titles-only] [--list]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
CHEATSHEETS_DIR = SKILL_ROOT / "references" / "cheatsheets"


def _read_title(path: Path) -> str:
    try:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                s = line.strip()
                if s.startswith("# "):
                    return s[2:].strip()
    except OSError:
        pass
    return path.stem.replace("_", " ")


def _score_file(path: Path, terms: list[str], titles_only: bool) -> tuple[int, str, list[str]]:
    title = _read_title(path)
    title_l = title.lower()
    name_l = path.name.lower()

    score = 0
    for term in terms:
        if term in title_l:
            score += 20
        if term in name_l:
            score += 15

    snippets: list[str] = []
    if not titles_only:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return score, title, snippets

        text_l = text.lower()
        for term in terms:
            count = text_l.count(term)
            if count:
                score += min(count, 25)

        if score > 0:
            for lineno, line in enumerate(text.splitlines(), start=1):
                line_l = line.lower()
                if any(t in line_l for t in terms):
                    compact = line.strip()
                    if compact and not compact.startswith("<!--"):
                        snippets.append(f"L{lineno}: {compact[:140]}")
                        if len(snippets) >= 3:
                            break
    return score, title, snippets


def main() -> int:
    parser = argparse.ArgumentParser(description="Search local OWASP Cheat Sheets.")
    parser.add_argument("query", nargs="*", help="Search keywords (case-insensitive).")
    parser.add_argument("--top", type=int, default=10, help="Max results to display (default: 10).")
    parser.add_argument("--titles-only", action="store_true", help="Match only file names and H1 titles.")
    parser.add_argument("--list", action="store_true", help="List all available cheat sheets.")
    args = parser.parse_args()

    if not CHEATSHEETS_DIR.is_dir():
        print(
            f"ERROR: {CHEATSHEETS_DIR} not found. Run scripts/sync_cheatsheets.py first.",
            file=sys.stderr,
        )
        return 1

    files = sorted(CHEATSHEETS_DIR.glob("*.md"), key=lambda p: p.name.lower())
    if args.list:
        for path in files:
            print(f"{path.name}\t{_read_title(path)}")
        return 0

    raw_query = " ".join(args.query).strip()
    if not raw_query:
        parser.error("Provide a search query or --list.")

    terms = [t for t in re.split(r"\s+", raw_query.lower()) if t]
    results: list[tuple[int, Path, str, list[str]]] = []
    for path in files:
        score, title, snippets = _score_file(path, terms, args.titles_only)
        if score > 0:
            results.append((score, path, title, snippets))

    results.sort(key=lambda r: (-r[0], r[1].name.lower()))
    if not results:
        print(f"No cheat sheets matched: {raw_query}")
        return 0

    for score, path, title, snippets in results[: max(1, args.top)]:
        rel_path = f"references/cheatsheets/{path.name}"
        print(f"[{score:3d}] {title} -> {rel_path}")
        for snip in snippets:
            print(f"      {snip}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
