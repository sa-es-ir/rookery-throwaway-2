import unittest

from textkit.shout import shout


class ShoutTest(unittest.TestCase):
    def test_umlaut(self):
        self.assertEqual(shout("schön"), "SCHÖN!")
