import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sync_problem_tags
from sync_problem_tags import load_tags, update_readme


class ProblemTagTests(unittest.TestCase):
    def setUp(self):
        self.content = (
            "# 1. Two Sum\n\n"
            "**Difficulty:** Easy<br>\n"
            "[View on LeetCode](https://leetcode.com/problems/two-sum/)\n\n"
            "---\n\n"
            "Problem text.\n"
        )
        self.courses = {1: ["Basic \u2014 Hash Usage"]}
        self.sets = {1: ["NeetCode 250", "Another set"], 2: ["Another set"]}

    def test_inserts_memberships_and_is_idempotent(self):
        result = update_readme(self.content, 1, self.courses, self.sets)
        self.assertIn(
            "**Difficulty:** Easy<br>\n"
            "**NeetCode course:** Basic \u2014 Hash Usage<br>\n"
            "**Problem sets:** NeetCode 250, Another set<br>\n",
            result,
        )
        self.assertTrue(result.endswith("---\n\nProblem text.\n"))
        self.assertEqual(update_readme(result, 1, self.courses, self.sets), result)

    def test_removes_stale_tags_and_omits_nonmembership(self):
        tagged = update_readme(self.content, 1, self.courses, self.sets)
        self.assertEqual(update_readme(tagged, 3, self.courses, self.sets), self.content)
        set_only = update_readme(tagged, 2, self.courses, self.sets)
        self.assertNotIn("**NeetCode course:**", set_only)
        self.assertIn("**Problem sets:** Another set<br>", set_only)

    def test_invalid_metadata_is_reported_for_a_member(self):
        with self.assertRaisesRegex(ValueError, "difficulty"):
            update_readme(self.content.replace("**Difficulty:** Easy<br>", ""), 1, self.courses, self.sets)
        with self.assertRaisesRegex(ValueError, "divider"):
            update_readme(self.content.replace("---", ""), 1, self.courses, self.sets)

    def test_duplicate_ids_in_a_list_are_rejected(self):
        data = {"courses": {}, "problem_sets": {"Example": [1, 1]}}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tags.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                load_tags(path)

    def test_check_and_sync_new_problem_and_set(self):
        data = {"courses": {}, "problem_sets": {"Example": [1]}}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            readme = root / "1-TwoSum" / "README.md"
            readme.parent.mkdir()
            readme.write_text(self.content, encoding="utf-8")
            tags_file = root / "tags.json"
            tags_file.write_text(json.dumps(data), encoding="utf-8")
            with (
                patch.object(sync_problem_tags, "ROOT", root),
                patch.object(sync_problem_tags, "TAGS_FILE", tags_file),
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                with patch("sys.argv", ["sync_problem_tags.py", "--check"]):
                    self.assertEqual(sync_problem_tags.main(), 1)
                    self.assertEqual(readme.read_text(encoding="utf-8"), self.content)
                with patch("sys.argv", ["sync_problem_tags.py"]):
                    self.assertEqual(sync_problem_tags.main(), 0)
                self.assertIn("**Problem sets:** Example<br>", readme.read_text(encoding="utf-8"))
                with patch("sys.argv", ["sync_problem_tags.py", "--check"]):
                    self.assertEqual(sync_problem_tags.main(), 0)


if __name__ == "__main__":
    unittest.main()
