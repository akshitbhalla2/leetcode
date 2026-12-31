# Contributing solutions

Use one top-level folder per LeetCode problem, named with its official problem
number and title (for example, `1299-ReplaceElementsWithGreatestElementOnRightSide`).
Keep the current solution for each language at the problem-folder root. Git
history preserves earlier revisions, so do not create `version/` folders or
duplicate a problem in another top-level folder. Timestamp-based
`problem-<number>` folders are placeholders and must be resolved to a real
problem before syncing.

Every problem `README.md` should use the same structure:

```markdown
# <number>. <problem title>

**Difficulty:** <Easy|Medium|Hard><br>
**NeetCode course:** <course and topic, if listed><br>
**Problem sets:** <set names, if listed><br>
[View on LeetCode](https://leetcode.com/problems/<problem-slug>/)

---

<problem statement or concise summary>
```

Each problem folder must have a root `README.md` with the matching numbered
title and canonical LeetCode link. An existing shortened folder title may be a
prefix of the full README title. Use the official LeetCode page for the full
statement rather than copying it into this repository.

Course and problem-set memberships come from the supplied list snapshot in
`tools/neetcode_problem_tags.json`. An absent tag means the problem is not listed in
that snapshot; it does not establish membership in any other list. Add future
sets to `problem_sets`, or update the course topics in `courses`, using
LeetCode problem numbers. Run `python tools/sync_problem_tags.py` after
updating the mapping or syncing new problems. It updates root problem READMEs
without changing their problem descriptions. The command
`python tools/sync_problem_tags.py --check` reports stale tags without
modifying files and runs in GitHub Actions. The check does not update a
README automatically; rerun the sync command after adding a problem.

Run `python tools/validate_problem_sync.py` before syncing. The GitHub Actions
check validates changed problem folders and rejects missing or mismatched
problem references, as well as duplicate LeetCode links. Configure this check
as required in branch protection if sync changes should be blocked from merging.
