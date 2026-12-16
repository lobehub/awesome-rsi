"""Refresh the three latest resource submissions from a full main-branch checkout."""

import argparse
from itertools import islice
from pathlib import Path
import re

from check_order import git, parse

ROOT = Path(__file__).resolve().parents[2]
START = "<!-- whats-new:start -->"
END = "<!-- whats-new:end -->"
REPO = "https://github.com/lobehub/awesome-rsi"
LIMIT = 3


def resources(markdown):
    groups, errors, _ = parse(markdown)
    if errors:
        raise ValueError(f"Cannot read resource list: {errors[0]}")
    return {item["url"]: item["title"] for group in groups.values() for item in group}


def recent_submissions(current):
    # Compare successive main snapshots so branch creation dates and line moves
    # do not count as additions. Several resources can land in one PR.
    history = git(ROOT, "log", "--first-parent", "--format=%H %cs %s", "--", "README.md")
    commits = history.splitlines()
    after = resources(git(ROOT, "show", "HEAD:README.md"))
    for commit, parent in zip(commits, commits[1:]):
        sha, date, subject = commit.split(" ", 2)
        previous = parent.split()[0]
        before = resources(git(ROOT, "show", previous + ":README.md"))
        removed = {before[url]: url for url in before.keys() - after.keys()}
        titles = []
        for url, title in after.items():
            if url not in current or url in before:
                continue
            # Follow a corrected link back to the original submission.
            if title in removed:
                current[removed[title]] = current.pop(url)
            else:
                titles.append(current.pop(url).replace("|", r"\|"))
        after = before
        if not titles:
            continue
        pr = re.search(r"\(#(\d+)\)$|^Merge pull request #(\d+)\b", subject)
        if pr:
            number = pr[1] or pr[2]
            source = f"[#{number}]({REPO}/pull/{number})"
        else:
            source = f"[{sha[:7]}]({REPO}/commit/{sha})"
        yield date, titles, source


def render(markdown):
    if markdown.count(START) != 1 or markdown.count(END) != 1:
        raise ValueError("Expected exactly one What's New block")
    prefix, rest = markdown.split(START)
    block, suffix = rest.split(END)
    # Editors can shorten a generated title into a sentence in the middle cell.
    summaries = {}
    for line in block.splitlines():
        if line.startswith("| ") and "](https://" in line:
            _, content = line.strip("|").split("|", 1)
            summary, source = content.rsplit("|", 1)
            summaries[source.strip()] = summary.strip()

    rows = [("Added", "What's New", "Review")]
    for date, titles, source in islice(recent_submissions(resources(markdown)), LIMIT):
        summary = summaries.get(source) or " · ".join(titles)
        rows.append((date, summary, source))
    if len(rows) - 1 < LIMIT:
        raise ValueError("Need three additions from the full README history")

    widths = [max(map(len, column)) for column in zip(*rows)]
    rows.insert(1, tuple("-" * width for width in widths))
    lines = []
    for row in rows:
        cells = [cell.ljust(width) for cell, width in zip(row, widths)]
        lines.append("| " + " | ".join(cells) + " |")
    table = "\n".join(lines)
    return f"{prefix}{START}\n{table}\n{END}{suffix}", table


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Print the table without editing README.md")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    original = readme.read_text(encoding="utf-8")
    updated, table = render(original)
    if args.preview:
        print(table)
        if updated != original:
            print("\nRefresh the README on a branch from main with `python3 -B .github/scripts/update_whats_new.py`.")
    elif updated != original:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
