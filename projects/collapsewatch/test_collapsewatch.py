import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import collapsewatch

class CollapseWatchTests(unittest.TestCase):
    def test_echo_of_system_prompt_halts(self):
        self.assertTrue(collapsewatch.halt(["be brief"], "be brief"))

    def test_repeated_phrase_halts(self):
        sample = "keep going now please " * 3
        self.assertTrue(collapsewatch.halt([sample], "other"))

    def test_ordinary_text_does_not_halt(self):
        self.assertFalse(collapsewatch.halt(["the port is 443 today"], "be brief"))

    def test_empty_samples_rejected(self):
        with self.assertRaises(ValueError):
            collapsewatch.halt([], "prompt")

if __name__ == "__main__":
    unittest.main()
