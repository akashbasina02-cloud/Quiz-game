"""Black-box regression tests against the C++17 console entry point."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
APP = ROOT / "Cpp-Quiz-Game" / "Cpp-Quiz-Game"
CORRECT = (1, 2, 1, 2, 3, 2, 2, 1, 1, 2)
WRONG = (4,) * 10


def attempt(answers, reply=None):
    result = "\n\n".join(map(str, answers)) + "\n"
    if reply is not None:
        result += reply + "\n"
    return result


class ConsoleRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.exe = Path(cls.tmp.name) / ("quiz.exe" if os.name == "nt" else "quiz")
        subprocess.run(
            [os.environ.get("CXX", "g++"), "-std=c++17", "-Wall", "-Wextra",
             "-Wpedantic", str(APP / "main.cpp"), "-o", str(cls.exe)],
            check=True, capture_output=True, text=True, timeout=60,
        )

    def run_quiz(self, input_text, *args):
        process = subprocess.run([str(self.exe), *args], input=input_text,
                                 capture_output=True, text=True, timeout=5)
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertNotIn("\x1b", process.stdout)
        return process.stdout

    def assert_final_score(self, output, value):
        self.assertRegex(output, rf"FINAL SCORE\s*:\s*{value}\s*/\s*10")

    def test_perfect_attempt_and_review(self):
        out = self.run_quiz("Ada\n1\n" + attempt(CORRECT, "n"))
        self.assert_final_score(out, 10)
        self.assertIn("No missed answers. Perfect score!", out)
        self.assertIn("Completed attempts: 1", out)
        self.assertIn("Best score: 10 / 10", out)

    def test_review_tracks_wrong_option_and_correct_option(self):
        answers = (4,) + CORRECT[1:]
        out = self.run_quiz("Ada\n1\n" + attempt(answers, "n"))
        self.assert_final_score(out, 9)
        self.assertIn("Q1: Which keyword is used to create a class in C++?", out)
        self.assertIn("Your answer:    define", out)
        self.assertIn("Correct answer: class", out)
        self.assertNotIn("Q2:", out)

    def test_replay_resets_score_and_measures_improvement(self):
        out = self.run_quiz("Ada\n1\n" + attempt(WRONG, "Y") + attempt(CORRECT, "n"))
        self.assert_final_score(out, 0)
        self.assert_final_score(out, 10)
        self.assertIn("Completed attempts: 2", out)
        self.assertIn("Best score: 10 / 10", out)
        self.assertIn("Most recent score: 10 / 10", out)
        self.assertIn("Change from first: +10 point(s)", out)
        self.assertEqual(len(re.findall(r"(?m)^  Q\d+:", out)), 10)

    def test_replay_decline_and_incomplete_attempt_excluded(self):
        out = self.run_quiz("Ada\n1\n" + attempt(CORRECT, "y") + "4\n")
        self.assertIn("Input ended. Session closed.", out)
        self.assertIn("Completed attempts: 1", out)
        self.assertIn("Most recent score: 10 / 10", out)
        self.assertNotIn("Change from first:", out)

    def test_malformed_answers_and_replay_are_rejected(self):
        out = self.run_quiz("\n2\n1\n1 garbage\n5\n" +
                            attempt(CORRECT, "not a choice") + "N\n")
        self.assertEqual(out.count("Invalid input!"), 3)
        self.assertEqual(out.count("Invalid choice!"), 1)
        self.assertIn("Welcome, Player!", out)
        self.assert_final_score(out, 10)

    def test_end_of_input_at_each_prompt(self):
        cases = ("", "Ada\n", "Ada\n1\n", "Ada\n1\n1\n",
                 "Ada\n1\n" + attempt(CORRECT))
        for text in cases:
            with self.subTest(text=text):
                self.run_quiz(text)

    def test_quick_drill_and_seed(self):
        result = self.run_quiz("Ada\n1\n" + attempt(CORRECT[:5], "n"), "--quick")
        self.assertRegex(result, r"FINAL SCORE\s*:\s*5\s*/\s*5")
        self.assertIn("Elapsed session time", result)
        a = self.run_quiz("Ada\n1\n" + attempt(WRONG, "n"), "--seed", "42")
        b = self.run_quiz("Ada\n1\n" + attempt(WRONG, "n"), "--seed", "42")
        review = lambda x: re.findall(r"(?m)^  Q\d+: (.*)$", x)
        self.assertEqual(review(a), review(b))
        self.assertEqual(len(review(a)), 10)
        self.assertNotEqual(review(a)[0], "Which keyword is used to create a class in C++?")

    def test_opt_in_history_and_interruption(self):
        history = Path(self.tmp.name) / "history.txt"
        history.write_text('unparseable row\n', encoding="utf-8")
        self.run_quiz("Ada One\n1\n" + attempt(CORRECT, "n"), "--history", str(history))
        out = self.run_quiz("Second Player\n1\n" + attempt(WRONG, "y") + "4\n",
                            "--history", str(history))
        self.assertIn("LOCAL LEADERBOARD", out)
        self.assertIn("1. Ada One | 10/10", out)
        self.assertIn("2. Second Player | 0/10", out)
        self.assertEqual(len(history.read_text().splitlines()), 3)
        quick = self.run_quiz("Third Player\n1\n" + attempt(CORRECT[:5], "n"),
                              "--quick", "--history", str(history))
        self.assertIn("1. Third Player | 5/5", quick)
        self.assertNotIn("Ada One | 10/10", quick)

    def test_invalid_seed_is_rejected(self):
        result = subprocess.run([str(self.exe), "--seed", "-2"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Invalid argument", result.stderr)

    def test_preserves_original_sample(self):
        sample = (APP / "data" / "input.txt").read_text(encoding="utf-8")
        out = self.run_quiz(sample)
        self.assert_final_score(out, 8)
        self.assertIn("Completed attempts: 1", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
