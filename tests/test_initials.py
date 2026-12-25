"""Tests for textkit.initials."""

import unittest

from textkit.initials import initials


class InitialsTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(initials("ada lovelace"), "AL")

    def test_empty_string(self):
        self.assertEqual(initials(""), "")

    def test_single_word(self):
        self.assertEqual(initials("Ada"), "A")

    def test_whitespace_runs_and_edges_collapse(self):
        self.assertEqual(initials("  ada   lovelace\n"), "AL")
        self.assertEqual(initials("ada\tlovelace"), "AL")

    def test_hyphens_split_words(self):
        self.assertEqual(initials("jean-luc picard"), "JLP")

    def test_hyphen_with_surrounding_whitespace(self):
        self.assertEqual(initials("ada - lovelace"), "AL")

    def test_consecutive_hyphens_do_not_produce_empty_initials(self):
        self.assertEqual(initials("jean--luc"), "JL")

    def test_other_punctuation_is_not_a_word_boundary(self):
        self.assertEqual(initials("ada_lovelace"), "A")
        self.assertEqual(initials("ada.lovelace"), "A")

    def test_already_uppercase(self):
        self.assertEqual(initials("ADA LOVELACE"), "AL")

    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):
            initials(123)
        with self.assertRaises(ValueError):
            initials(None)


if __name__ == "__main__":
    unittest.main()
