# Evaluations

Changing instructions changes behavior, not always as intended. An evaluation is a small, fixed set of real tasks run whenever the instructions agents follow change, to check that agents still produce in-scope, in-style changes. It applies to a project's own `AGENTS.md`, settings and templates, and to the handbook itself; the handbook's own results are in [evaluation results](../../evaluations.md).

## EVAL-01 — Keep a small set of real tasks with known good results

**Applies when:** agents do regular work in a repository · **Enforcement:** review · **Check:** the repository has an evaluation set of at least five tasks covering its common task types, each with acceptance checks.

Pick five to twenty tasks from real, finished work: a feature, a bug fix, a refactoring, a test addition and a knowledge task such as an investigation. For each, record the starting commit, the request exactly as written ([task request templates](templates/task-requests.md)), and how the result is judged: the tests that must pass, the files that may and must not change, and the rules a reviewer checks. Use tasks whose good answer is known, so the evaluation measures the instructions, not the difficulty of the problem.

## EVAL-02 — Run the evaluation when instructions change

**Applies when:** `AGENTS.md`, the settings, templates, the handbook version or the agent tool changes · **Enforcement:** review · **Check:** the change's pull request reports the evaluation results before and after.

Run each task from its starting commit with the old and the new instructions, several times if the agent's results vary, and compare:

- **Correctness:** the required tests pass.
- **Scope:** only allowed files changed; no unrelated formatting, renames or refactoring ([REV-01](../shared/code-review.md#rev-01--change-only-what-the-task-needs)).
- **Style:** the result matches local conventions and cites the right rules.
- **Process:** a plan was written when required, verification was reported honestly ([FLOW-05](../shared/change-workflow.md#flow-05--verify-before-saying-done)), and the agent asked where the rules say to ask.
- **Cost:** time and tokens used.

A change to the instructions that makes results worse is revised or dropped, however reasonable it sounds.

## EVAL-03 — Keep evaluation tasks free of private data and current

**Applies when:** maintaining the evaluation set · **Enforcement:** review · **Check:** tasks use synthetic data, and the set is reviewed when the code or the common kinds of work change.

Use synthetic data and remove secrets and personal data from tasks taken from real work. Replace tasks that no longer resemble current work, and add a task whenever a recurring agent mistake is found, so the mistake stays fixed.
