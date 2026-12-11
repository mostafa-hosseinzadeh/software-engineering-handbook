# Handbook evaluations

A small, fixed set of tasks run against a synthetic project to check that agents following the handbook produce in-scope, in-style changes ([EVAL-01 to EVAL-03](../docs/v0/adoption/evaluations.md)). Results are published in [docs/evaluations.md](../docs/evaluations.md); the evidence of each run is in `runs/`.

## Layout

- `fixture/`: the synthetic project (a small shop with tests, a changelog, a user guide and a legacy file that must not be reformatted).
- `variants/baseline/`: an `AGENTS.md` with only the test command, as many repositories have.
- `variants/handbook/`: an `AGENTS.md` from the handbook template and a `handbook.settings.json`.
- `tasks/tasks.json`: the requests, the files each task may change, and the checks used to score it.
- `prompt.md`: the prompt given to every run; only the variant differs.
- `score.py`: the automatic checks (tests, changed files, untouched files, test assertions).
- `summarize.py`: scores every run in a folder, adds behavior indicators (test committed first, work on a branch, requirement file, concern raised, handoff parts) and prints a table per task and variant.
- `runs/<date>/`: the diffs, reports and scores of each run.

## Running

For each task and variant: copy `fixture/` and the variant's files into a fresh folder, commit them as the baseline, give an agent `prompt.md` with the task's request, then run `python3 evals/score.py <run folder> <task id>` and review the diff and report against the task's checks.
