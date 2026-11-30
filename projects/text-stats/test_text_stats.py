"""Unit tests for text_stats.py. Run from the repository root:

uv run python -m unittest discover -s projects/text-stats -v
"""

from __future__ import annotations

import io
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import text_stats

SAMPLE = Path(__file__).resolve().parent / "sample.txt"


class NormalizeWordsTests(unittest.TestCase):
    def test_lowercases_and_splits_on_punctuation(self) -> None:
        self.assertEqual(
            text_stats.normalize_words("AI, ai! Hello-World"),
            ["ai", "ai", "hello", "world"],
        )

    def test_keeps_apostrophes_and_digits(self) -> None:
        self.assertEqual(
            text_stats.normalize_words("Don't use GPT4"), ["don't", "use", "gpt4"]
        )

    def test_empty_text_has_no_words(self) -> None:
        self.assertEqual(text_stats.normalize_words(""), [])


class TopWordsTests(unittest.TestCase):
    def test_sorts_by_count_then_alphabetically(self) -> None:
        counts = Counter(["b", "a", "b", "c", "a", "b"])
        self.assertEqual(
            text_stats.top_words(counts, 3), [("b", 3), ("a", 2), ("c", 1)]
        )

    def test_ties_are_alphabetical(self) -> None:
        self.assertEqual(
            text_stats.top_words(Counter(["b", "a"]), 2), [("a", 1), ("b", 1)]
        )

    def test_top_n_limits_the_result(self) -> None:
        self.assertEqual(text_stats.top_words(Counter(["a", "a", "b"]), 1), [("a", 2)])


class SummarizeTextTests(unittest.TestCase):
    def test_counts(self) -> None:
        text = "ai builds ai\nsecond line"
        summary = text_stats.summarize_text(text, 1)
        self.assertEqual(summary["lines"], 2)
        self.assertEqual(summary["words"], 5)
        self.assertEqual(summary["characters"], len(text))
        self.assertEqual(summary["top_words"], [("ai", 2)])

    def test_empty_text(self) -> None:
        summary = text_stats.summarize_text("", 5)
        self.assertEqual(
            summary, {"lines": 0, "words": 0, "characters": 0, "top_words": []}
        )


class CommandLineTests(unittest.TestCase):
    def run_main(self, *argv: str) -> str:
        buffer = io.StringIO()
        with patch("sys.argv", ["text_stats.py", *argv]), redirect_stdout(buffer):
            text_stats.main()
        return buffer.getvalue()

    def test_sample_file_matches_the_readme(self) -> None:
        output = self.run_main(str(SAMPLE))
        self.assertEqual(
            output,
            "File: sample.txt\n"
            "Lines: 3\n"
            "Words: 13\n"
            "Characters: 81\n"
            "Top words:\n"
            "  ai: 2\n"
            "  engineering: 2\n"
            "  and: 1\n"
            "  blends: 1\n"
            "  build: 1\n",
        )

    def test_top_option(self) -> None:
        output = self.run_main(str(SAMPLE), "--top", "1")
        self.assertTrue(output.endswith("Top words:\n  ai: 2\n"))

    def test_text_without_words_prints_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            empty = Path(tmp) / "empty.txt"
            empty.write_text("", encoding="utf-8")
            output = self.run_main(str(empty))
        self.assertIn("Top words: (none)", output)


if __name__ == "__main__":
    unittest.main()
