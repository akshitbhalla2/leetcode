import tempfile
import unittest
from pathlib import Path

from validate_problem_sync import validate_readme


class ValidateReadmeTests(unittest.TestCase):
    def test_shortened_folder_title_with_full_title_and_link(self):
        with tempfile.TemporaryDirectory() as directory:
            readme = Path(directory) / "README.md"
            readme.write_text(
                "# 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold\n"
                "**Difficulty:** Medium\n"
                "[View on LeetCode](https://leetcode.com/problems/"
                "number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)\n"
                "---\n",
                encoding="utf-8",
            )
            self.assertEqual(
                validate_readme(readme, "1343", "NumberofSubarraysOfSizeKandAverage"),
                [],
            )

    def test_unrelated_folder_and_truncated_link_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            readme = Path(directory) / "README.md"
            readme.write_text(
                "# 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold\n"
                "**Difficulty:** Medium\n"
                "[View on LeetCode](https://leetcode.com/problems/"
                "number-of-sub-arrays-of-size-k-and-average/)\n"
                "---\n",
                encoding="utf-8",
            )
            errors = validate_readme(readme, "1343", "UnrelatedProblem")
            self.assertTrue(any("title does not match the problem folder" in error for error in errors))
            self.assertTrue(any("LeetCode link does not match the README title" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
