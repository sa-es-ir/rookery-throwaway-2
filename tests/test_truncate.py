"""Tests for textkit.truncate."""

import unittest

from textkit.truncate import truncate


class TruncateTests(unittest.TestCase):
    def test_fits_unchanged(self):
        self.assertEqual(truncate("hello", 10), "hello")
        self.assertEqual(truncate("hello", 5), "hello")
        self.assertEqual(truncate("hi", 2), "hi")

    def test_default_suffix(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_word_boundary_cut(self):
        self.assertEqual(truncate("hello world", 10), "hello...")
        self.assertEqual(truncate("the quick brown fox", 13), "the quick...")

    def test_no_space_before_suffix(self):
        self.assertEqual(truncate("hello world", 9), "hello...")
        self.assertEqual(truncate("hello  world", 9), "hello...")

    def test_hard_cut_without_boundary(self):
        self.assertEqual(truncate("abcdefgh", 5), "ab...")

    def test_custom_suffix(self):
        self.assertEqual(truncate("hello world", 9, suffix="!"), "hello!")
        self.assertEqual(truncate("hello world", 5, suffix=""), "hello")
        self.assertEqual(truncate("a b", 2, suffix=""), "a")

    def test_width_shorter_than_suffix(self):
        with self.assertRaises(ValueError):
            truncate("hello world", 2)
        self.assertEqual(truncate("anything", 3), "...")

    def test_type_validation(self):
        with self.assertRaises(ValueError):
            truncate(123, 10)
        with self.assertRaises(ValueError):
            truncate("hi", "10")
        with self.assertRaises(ValueError):
            truncate("hi", 10, 3)
        with self.assertRaises(ValueError):
            truncate("hi", True)
        with self.assertRaises(ValueError):
            truncate(None, 10)

    def test_length_in_code_points(self):
        self.assertEqual(truncate("héllo wörld", 8), "héllo...")


if __name__ == "__main__":
    unittest.main()
