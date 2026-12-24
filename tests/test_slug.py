"""Tests for textkit.slug."""

import unittest

from textkit.slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_lowercase_and_separator(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_runs_collapse_to_one_hyphen(self):
        self.assertEqual(slugify("foo  bar"), "foo-bar")

    def test_strips_hyphens_and_whitespace_from_both_ends(self):
        self.assertEqual(slugify("  --Hello World--  "), "hello-world")
        self.assertEqual(slugify("---hello---"), "hello")

    def test_underscore_and_punctuation_are_separators(self):
        self.assertEqual(slugify("foo_bar.baz"), "foo-bar-baz")

    def test_digits_kept(self):
        self.assertEqual(slugify("Room 101"), "room-101")

    def test_already_a_slug_unchanged(self):
        self.assertEqual(slugify("already-slug"), "already-slug")

    def test_empty_and_all_separators(self):
        self.assertEqual(slugify(""), "")
        self.assertEqual(slugify("!!!@@@"), "")

    def test_non_ascii_stripped(self):
        self.assertEqual(slugify("café"), "caf")

    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):
            slugify(123)
        with self.assertRaises(ValueError):
            slugify(None)


if __name__ == "__main__":
    unittest.main()
