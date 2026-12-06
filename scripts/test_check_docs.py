"""Unit tests for check_docs.py. Run: python -m unittest discover -s scripts -v"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import check_docs


def write(root: Path, name: str, text: str) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


class SlugTests(unittest.TestCase):
    def test_matches_github_for_the_roadmap_headings(self) -> None:
        cases = {
            "Phase 1 · Async Python, uv and Pydantic V2": "phase-1--async-python-uv-and-pydantic-v2",
            "Phase 3D (new) · AI-assisted coding with free tools": (
                "phase-3d-new--ai-assisted-coding-with-free-tools"
            ),
            "Absolute exclusions: do not touch": "absolute-exclusions-do-not-touch",
            "1.4 uv package manager (1 day)": "14-uv-package-manager-1-day",
            "Checks": "checks",
        }
        for heading, expected in cases.items():
            with self.subTest(heading=heading):
                self.assertEqual(check_docs.slug(heading), expected)

    def test_emoji_is_dropped_and_leaves_a_leading_hyphen(self) -> None:
        self.assertEqual(check_docs.slug("✅ Checks"), "-checks")

    def test_underscore_is_kept(self) -> None:
        self.assertEqual(check_docs.slug("my_function"), "my_function")


class AnchorTests(unittest.TestCase):
    def test_repeated_headings_get_numeric_suffixes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md = write(
                Path(tmp),
                "a.md",
                "# T\n\n## Study plan\n\n## Study plan\n\n## `Code` **bold**\n",
            )
            self.assertEqual(
                check_docs.anchors(md), {"t", "study-plan", "study-plan-1", "code-bold"}
            )

    def test_headings_inside_code_fences_are_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md = write(Path(tmp), "a.md", "# Real\n\n```bash\n# not a heading\n```\n")
            self.assertEqual(check_docs.anchors(md), {"real"})


class CheckLinksTests(unittest.TestCase):
    def test_good_links_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root,
                "README.md",
                "[a](docs/a.md#intro) [dir](docs/) [self](#top)\n\n# Top\n",
            )
            write(root, "docs/a.md", "# Intro\n")
            self.assertEqual(check_docs.check_links(root), [])

    def test_missing_file_and_missing_anchor_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "README.md", "[x](nope.md)\n[y](docs/a.md#missing)\n")
            write(root, "docs/a.md", "# Intro\n")
            problems = check_docs.check_links(root)
            self.assertEqual(len(problems), 2)
            self.assertIn("README.md:1: broken link to nope.md", problems[0])
            self.assertIn(
                "README.md:2: no heading for anchor docs/a.md#missing", problems[1]
            )

    def test_external_links_code_spans_and_fences_are_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            text = (
                "[web](https://example.com/x) [mail](mailto:a@b.c)\n"
                "`[not a link](missing.md)`\n"
                "```\n[also not](missing.md)\n```\n"
            )
            write(root, "README.md", text)
            self.assertEqual(check_docs.check_links(root), [])

    def test_archive_folder_is_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "docs/archive/old.md", "[gone](missing.md)\n")
            self.assertEqual(check_docs.check_links(root), [])

    def test_root_relative_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "docs/deep/x.md", "[r](/README.md) [bad](/nope.md)\n")
            write(root, "README.md", "# R\n")
            problems = check_docs.check_links(root)
            self.assertEqual(len(problems), 1)
            self.assertIn("/nope.md", problems[0])


TABLE_A = """| Phase | Module | Hours | Status |
| :---: | :--- | ---: | :--- |
| [**01**](x.md) | One | 60 | 🔄 In progress |
| [**03C**](y.md) | Three C | 10 | ⏳ Not started |
"""
TABLE_B = """| Phase | Title | Hours | Plan weeks | Status | Folder |
| :---: | --- | ---: | ---: | --- | --- |
| 1 | One | 60 | 5 | 🔄 In progress | [f](./f/README.md) |
| 3C | Three C | 10 | 1 | ⏳ Not started | [g](./g/README.md) |
"""


class StatusSyncTests(unittest.TestCase):
    def test_normalise_phase(self) -> None:
        self.assertEqual(check_docs.normalise_phase("[**01**](x.md)"), "1")
        self.assertEqual(check_docs.normalise_phase("03C"), "3C")
        self.assertEqual(check_docs.normalise_phase("10"), "10")
        self.assertEqual(check_docs.normalise_phase("3d"), "3D")

    def test_table_statuses(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = write(
                Path(tmp), "a.md", "# Title\n\nSome text\n\n" + TABLE_A + "\nAfter\n"
            )
            self.assertEqual(
                check_docs.table_statuses(path),
                {"1": "🔄 In progress", "3C": "⏳ Not started"},
            )

    def test_matching_tables_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            a = write(Path(tmp), "a.md", TABLE_A)
            b = write(Path(tmp), "b.md", TABLE_B)
            self.assertEqual(check_docs.check_status_sync(a, b), [])

    def test_a_changed_status_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            a = write(Path(tmp), "a.md", TABLE_A)
            b = write(
                Path(tmp), "b.md", TABLE_B.replace("⏳ Not started", "🔄 In progress")
            )
            problems = check_docs.check_status_sync(a, b)
            self.assertEqual(len(problems), 1)
            self.assertIn("phase 3C", problems[0])

    def test_a_missing_phase_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            a = write(Path(tmp), "a.md", TABLE_A)
            b = write(Path(tmp), "b.md", TABLE_B.rsplit("\n", 2)[0] + "\n")
            problems = check_docs.check_status_sync(a, b)
            self.assertEqual(len(problems), 1)
            self.assertIn("None", problems[0])

    def test_no_table_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            a = write(Path(tmp), "a.md", "no table here\n")
            b = write(Path(tmp), "b.md", TABLE_B)
            self.assertEqual(len(check_docs.check_status_sync(a, b)), 1)


class RepositoryTests(unittest.TestCase):
    def test_this_repository_passes(self) -> None:
        self.assertEqual(check_docs.check_links(check_docs.ROOT), [])
        self.assertEqual(
            check_docs.check_status_sync(
                check_docs.ROOT / "README.md", check_docs.ROOT / "phases" / "README.md"
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()
