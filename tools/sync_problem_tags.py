import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TAGS_FILE = ROOT / "tools" / "neetcode_problem_tags.json"
PROBLEM_FOLDER = re.compile(r"^(\d+)-.+$")
DIFFICULTY = re.compile(
    r"^\*\*Difficulty:\*\*[ \t]+(?:Easy|Medium|Hard)(?:<br>)?[ \t]*$",
    re.IGNORECASE | re.MULTILINE,
)
DIVIDER = re.compile(r"^---[ \t]*$", re.MULTILINE)
TAG_LINE = re.compile(
    r"^\*\*(?:NeetCode course|Problem sets):\*\*[^\n]*(?:\n|$)",
    re.MULTILINE,
)


def load_tags(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    courses = {}
    problem_sets = {}
    for course, topics in data["courses"].items():
        for topic, ids in topics.items():
            if len(ids) != len(set(ids)):
                raise ValueError(f"Duplicate problem ID in {course}: {topic}")
            for problem_id in ids:
                courses.setdefault(problem_id, []).append(f"{course} \u2014 {topic}")
    for name, ids in data["problem_sets"].items():
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate problem ID in {name}")
        for problem_id in ids:
            problem_sets.setdefault(problem_id, []).append(name)
    return courses, problem_sets


def update_readme(content, problem_id, courses, problem_sets):
    course_tags = courses.get(problem_id, [])
    set_tags = problem_sets.get(problem_id, [])
    divider = DIVIDER.search(content)
    if not divider:
        if course_tags or set_tags or TAG_LINE.search(content):
            raise ValueError("missing metadata divider")
        return content

    header, body = content[:divider.start()], content[divider.start():]
    header = TAG_LINE.sub("", header)
    if not course_tags and not set_tags:
        return header + body

    difficulty = DIFFICULTY.search(header)
    if not difficulty:
        raise ValueError("missing or invalid difficulty line")
    difficulty_line = difficulty.group().rstrip()
    if not difficulty_line.lower().endswith("<br>"):
        difficulty_line += "<br>"
    tag_lines = []
    if course_tags:
        tag_lines.append(f"**NeetCode course:** {', '.join(course_tags)}<br>")
    if set_tags:
        tag_lines.append(f"**Problem sets:** {', '.join(set_tags)}<br>")
    replacement = "\n".join([difficulty_line, *tag_lines])
    return header[:difficulty.start()] + replacement + header[difficulty.end():] + body


def main():
    parser = argparse.ArgumentParser(
        description="Synchronize README memberships from tools/neetcode_problem_tags.json."
    )
    parser.add_argument(
        "--check", action="store_true", help="Report stale tags without changing files."
    )
    args = parser.parse_args()
    courses, problem_sets = load_tags(TAGS_FILE)
    changed = []
    for folder in sorted(ROOT.iterdir()):
        match = PROBLEM_FOLDER.match(folder.name)
        readme = folder / "README.md"
        if not folder.is_dir() or not match or not readme.is_file():
            continue
        content = readme.read_text(encoding="utf-8")
        try:
            updated = update_readme(content, int(match.group(1)), courses, problem_sets)
        except ValueError as error:
            print(f"{readme.relative_to(ROOT)}: {error}", file=sys.stderr)
            return 1
        if updated != content:
            changed.append((readme, updated))
    if args.check and changed:
        for readme, _ in changed:
            print(f"{readme.relative_to(ROOT)}: stale problem tags", file=sys.stderr)
        print("Run python tools/sync_problem_tags.py to update them.", file=sys.stderr)
        return 1
    if not args.check:
        for readme, updated in changed:
            readme.write_text(updated, encoding="utf-8")
    print(f"{'Would update' if args.check else 'Updated'} {len(changed)} README(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
