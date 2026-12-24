"""Tests for textkit.truncate."""

import unittest

from textkit.truncate import truncate


class TruncateTests(unittest.TestCase):
    def test_shorter_than_width_unchanged(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_exactly_width_unchanged(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_longer_text_truncated_to_width_with_one_ellipsis(self):
        result = truncate("hello world", 5)
        self.assertEqual(result, "hell…")
        self.assertEqual(len(result), 5)
        self.assertEqual(result.count("…"), 1)

    def test_emoji_text_truncated_by_code_points(self):
        result = truncate("a😀bc", 3)
        self.assertEqual(result, "a😀…")
        self.assertEqual(len(result), 3)

    def test_width_one_yields_only_ellipsis(self):
        self.assertEqual(truncate("hello", 1), "…")

    def test_empty_text_unchanged(self):
        self.assertEqual(truncate("", 5), "")

    def test_width_zero_or_negative_rejected(self):
        with self.assertRaises(ValueError):
            truncate("hello", 0)
        with self.assertRaises(ValueError):
            truncate("hello", -1)

    def test_non_string_text_rejected(self):
        with self.assertRaises(ValueError):
            truncate(123, 5)
        with self.assertRaises(ValueError):
            truncate(None, 5)

    def test_non_int_width_rejected(self):
        with self.assertRaises(ValueError):
            truncate("hello", "5")
        with self.assertRaises(ValueError):
            truncate("hello", None)
        with self.assertRaises(ValueError):
            truncate("hello", 3.5)
        with self.assertRaises(ValueError):
            truncate("hello", True)


if __name__ == "__main__":
    unittest.main()
