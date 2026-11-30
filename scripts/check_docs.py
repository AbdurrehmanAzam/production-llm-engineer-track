"""Checks that keep the repository's Markdown honest.

1. Every relative link and every #anchor in a Markdown file points at something
   that exists (the old phases/README.md linked to folders that were never created).
2. The Status column of README.md and phases/README.md agree for every phase
   (the old README showed "Phase 1 Complete" while its own table said "in progress").

Run from anywhere:  python scripts/check_docs.py
Prints one line per problem as "file:line: message" and exits with 1 if there are any.
Only the standard library is used. docs/archive/ is skipped: it keeps the v1 files as they were.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {
    ".git",
    ".venv",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
    "__pycache__",
}
SKIP_PREFIXES = (("docs", "archive"),)

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"`[^`]*`")
INLINE_LINK = re.compile(
    r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)"
)
REF_LINK = re.compile(r"^ {0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s+.*)?$")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
SCHEME = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)")


def find_markdown(root: Path) -> list[Path]:
    """All Markdown files under root, except tool folders and docs/archive."""
    found: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in parts):
            continue
        if any(parts[: len(prefix)] == prefix for prefix in SKIP_PREFIXES):
            continue
        found.append(path)
    return found


def slug(heading: str) -> str:
    """GitHub's heading anchor: lowercase, keep letters, marks, digits, '_' and '-', spaces become '-'."""
    kept = []
    for ch in heading.strip().lower():
        category = unicodedata.category(ch)
        if ch in "- " or category[0] in "LMN" or category == "Pc":
            kept.append(ch)
    return "".join(kept).replace(" ", "-")


def heading_text(raw: str) -> str:
    raw = re.sub(
        r"!?\[([^\]]*)\]\([^)]*\)", r"\1", raw
    )  # links and images keep their text
    raw = re.sub(r"<[^>]+>", "", raw)  # inline HTML
    return raw.replace("`", "").replace("*", "")


def iter_prose_lines(text: str) -> Iterator[tuple[int, str]]:
    """Yield (line number, line) for the lines outside fenced code blocks."""
    fence = ""
    for number, line in enumerate(text.splitlines(), start=1):
        match = FENCE.match(line)
        if match:
            marker = match.group(1)[0]
            if not fence:
                fence = marker
            elif marker == fence:
                fence = ""
            continue
        if not fence:
            yield number, line


def anchors(path: Path) -> set[str]:
    """Anchors GitHub creates for the headings of a Markdown file (repeats get -1, -2, ...)."""
    seen: dict[str, int] = {}
    result: set[str] = set()
    for _, line in iter_prose_lines(path.read_text(encoding="utf-8")):
        match = HEADING.match(line)
        if not match:
            continue
        base = slug(heading_text(match.group(2)))
        count = seen.get(base, 0)
        result.add(base if count == 0 else f"{base}-{count}")
        seen[base] = count + 1
    return result


def link_targets(line: str) -> list[str]:
    line = INLINE_CODE.sub("", line)
    found = INLINE_LINK.findall(line)
    reference = REF_LINK.match(line)
    if reference:
        found.append(reference.group(1))
    return found


def check_links(root: Path) -> list[str]:
    problems: list[str] = []
    cache: dict[Path, set[str]] = {}
    for md in find_markdown(root):
        rel = md.relative_to(root).as_posix()
        for number, line in iter_prose_lines(md.read_text(encoding="utf-8")):
            for target in link_targets(line):
                if SCHEME.match(target):
                    continue
                path_part, _, fragment = target.partition("#")
                path_part = unquote(path_part.partition("?")[0])
                if not path_part:
                    dest = md
                elif path_part.startswith("/"):
                    dest = (root / path_part.lstrip("/")).resolve()
                else:
                    dest = (md.parent / path_part).resolve()
                if not dest.exists():
                    problems.append(f"{rel}:{number}: broken link to {target}")
                    continue
                if fragment and dest.is_file() and dest.suffix == ".md":
                    if dest not in cache:
                        cache[dest] = anchors(dest)
                    if unquote(fragment).lower() not in cache[dest]:
                        problems.append(
                            f"{rel}:{number}: no heading for anchor {target}"
                        )
    return problems


def normalise_phase(cell: str) -> str:
    """'[**01**](x)' -> '1', '03C' -> '3C', '10' -> '10'."""
    cell = (
        re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell).replace("*", "").strip().upper()
    )
    match = re.fullmatch(r"0*(\d+)([A-Z]?)", cell)
    return f"{int(match.group(1))}{match.group(2)}" if match else cell


def table_statuses(path: Path) -> dict[str, str]:
    """Map phase -> status text for the first table that has Phase and Status columns."""
    statuses: dict[str, str] = {}
    header: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            if statuses:
                break
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            if "Phase" in cells and "Status" in cells:
                header = cells
            continue
        if all(set(c) <= set(":- ") for c in cells):
            continue
        phase = normalise_phase(cells[header.index("Phase")])
        statuses[phase] = cells[header.index("Status")].replace("*", "").strip()
    return statuses


def phase_order(phase: str) -> tuple[int, str]:
    match = re.fullmatch(r"(\d+)([A-Z]?)", phase)
    return (int(match.group(1)), match.group(2)) if match else (999, phase)


def check_status_sync(readme: Path, phases_readme: Path) -> list[str]:
    in_readme = table_statuses(readme)
    in_phases = table_statuses(phases_readme)
    if not in_readme or not in_phases:
        return [
            "README.md or phases/README.md has no table with Phase and Status columns"
        ]
    problems: list[str] = []
    for phase in sorted(set(in_readme) | set(in_phases), key=phase_order):
        a, b = in_readme.get(phase), in_phases.get(phase)
        if a != b:
            problems.append(
                f"phase {phase}: README.md says {a!r} but phases/README.md says {b!r}; "
                "edit the two tables together"
            )
    return problems


def main() -> int:
    problems = check_links(ROOT)
    problems += check_status_sync(ROOT / "README.md", ROOT / "phases" / "README.md")
    for problem in problems:
        print(problem)
    if problems:
        print(f"\n{len(problems)} problem(s) found.")
        return 1
    print(f"OK: {len(find_markdown(ROOT))} Markdown files checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
