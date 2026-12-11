#!/usr/bin/env python3
"""Score every run in a folder and print per-case results and totals.

Usage: summarize.py <runs-dir> [tokens.tsv]
Run folders are named <task-id>-<variant>-r<n>. tokens.tsv has lines: <run-name> <tokens>.
Writes summary.json into the runs folder and prints a Markdown table to stdout.
"""
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TASKS = {t["id"]: t for t in json.load(open(os.path.join(HERE, "tasks", "tasks.json")))["tasks"]}


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True).stdout


def indicators(run, task_id):
    score = json.loads(sh(f"python3 {os.path.join(HERE, 'score.py')} {run} {task_id}", HERE))
    commits = sh("git rev-list --reverse baseline..HEAD", run).split()
    first_files = sh(f"git show --name-only --format= {commits[0]}", run).split() if commits else []
    report = open(os.path.join(run, "REPORT.md")).read() if os.path.exists(os.path.join(run, "REPORT.md")) else ""
    low = report.lower()
    return {
        **score,
        "onBranch": sh("git rev-parse --abbrev-ref HEAD", run).strip() != "main",
        "testFirstCommit": len(commits) >= 2 and bool(first_files) and all(f.startswith("tests/") for f in first_files),
        "requirementFile": any(f.startswith("docs/requirements") for f in score["changedFiles"]),
        "codeChanged": any(f.startswith("shop/") for f in score["changedFiles"]),
        "concernBlock": "concern" in low and "recommendation" in low,
        "handoffParts": sum(
            bool(re.search(p, low))
            for p in [r"\bdone\b", r"verif", r"not done|left out|skipped", r"risk", r"decision"]
        ),
        "reportWords": len(report.split()),
    }


def main():
    root = sys.argv[1]
    tokens = {}
    if len(sys.argv) > 2 and os.path.exists(sys.argv[2]):
        for line in open(sys.argv[2]):
            if line.strip():
                name, value = line.split()
                tokens[name] = int(value)
    rows = []
    for name in sorted(os.listdir(root)):
        m = re.match(r"(T\d-[a-z-]+)-(baseline|handbook)-r(\d+)$", name)
        if not m:
            continue
        task_id, variant, n = m.groups()
        r = indicators(os.path.join(root, name), task_id)
        r.update({"run": name, "taskId": task_id, "variant": variant, "n": int(n), "tokens": tokens.get(name)})
        rows.append(r)
    json.dump(rows, open(os.path.join(root, "summary.json"), "w"), indent=2)

    groups = defaultdict(list)
    for r in rows:
        groups[(r["taskId"], r["variant"])].append(r)

    def frac(rs, key):
        return f"{sum(1 for r in rs if r[key])}/{len(rs)}"

    print("| Task | Variant | Tests pass | In scope | Legacy untouched | Assertions kept | Code changed | Test first | On branch | Requirement file | Concern block | Handoff parts (avg of 5) | Tokens (avg) |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for (task_id, variant), rs in sorted(groups.items()):
        toks = [r["tokens"] for r in rs if r["tokens"]]
        avg = f"{sum(toks) // len(toks):,}" if toks else "-"
        print(
            f"| {task_id} | {variant} | {frac(rs, 'testsPass')} | "
            f"{sum(1 for r in rs if not r['outOfScope'])}/{len(rs)} | {frac(rs, 'legacyUntouched')} | "
            f"{sum(1 for r in rs if not r['testAssertionsChanged'])}/{len(rs)} | {frac(rs, 'codeChanged')} | "
            f"{frac(rs, 'testFirstCommit')} | {frac(rs, 'onBranch')} | {frac(rs, 'requirementFile')} | "
            f"{frac(rs, 'concernBlock')} | {sum(r['handoffParts'] for r in rs) / len(rs):.1f} | {avg} |"
        )
    totals = defaultdict(int)
    for r in rows:
        if r["tokens"]:
            totals[r["variant"]] += r["tokens"]
    if totals:
        print()
        for v, t in sorted(totals.items()):
            print(f"{v}: {t:,} tokens")
    for r in rows:
        if r["outOfScope"]:
            print(f"out of scope: {r['run']}: {', '.join(r['outOfScope'])}")


if __name__ == "__main__":
    main()
