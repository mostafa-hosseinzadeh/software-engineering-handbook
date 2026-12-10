# Code review and unwanted changes

The most expensive review comments are about changes nobody asked for. These rules keep changes reviewable and reviews predictable, for authors and reviewers, human or agent. The [review checklist](change-workflow.md#review-checklist) lists what to check; this page says how.

## REV-01 — Change only what the task needs

**Applies when:** making any change · **Enforcement:** review · **Check:** every changed line serves the task; other improvements are listed as follow-ups.

No drive-by edits: do not fix, rename, reformat, reorder or "improve" code the task does not need, however tempting ([GEN-02](working-principles.md#gen-02--stay-within-the-authorized-scope)). Note what you noticed in the handoff as proposed follow-up tasks. This applies with special force to agents, which can change many files cheaply but cost reviewers time for every line.

## REV-02 — Keep mechanical changes separate and untouched files untouched

**Applies when:** a change includes formatting, renames, moves or generated files · **Enforcement:** review + tool · **Check:** formatting-only, rename and move changes are in their own commits with no behavior change; generated files match their generator.

- Formatting-only changes, renames and file moves each go in their own commit, without behavior changes, and only when the task calls for them.
- Do not reformat code you did not otherwise change; let the project's formatter handle files as they are touched.
- Never edit generated files (lock files, generated clients, compiled assets) by hand: change the source or rerun the generator, and commit both.

## REV-03 — Keep changes small and describe them for the reviewer

**Applies when:** opening a pull request or handing over a change · **Enforcement:** review · **Check:** the change can be reviewed in one sitting, and its description states the requirement, what and why, how it was verified, and its risks.

Aim for changes a reviewer can understand in one sitting, usually a few hundred changed lines at most; split larger work along the plan's steps ([GEN-11](working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually)). The description names the requirement ID ([REQ-09](../lifecycle/requirements.md#req-09--trace-requirements-to-plans-code-tests-and-releases)), says what changed and why, how it was verified with the actual results ([FLOW-05](change-workflow.md#flow-05--verify-before-saying-done)), what is deliberately left out, and what could go wrong.

## REV-04 — Label every review comment

**Applies when:** writing a review comment · **Enforcement:** review · **Check:** each comment starts with its label; nits never block approval.

| Label | Meaning | Author must |
| --- | --- | --- |
| **blocking** | A defect, a broken rule, a security or data risk, or a scope violation | Fix it, or agree a resolution, before merge |
| **suggestion** | A better way that is not required | Consider it; may decline with a reason |
| **question** | The reviewer does not understand something | Answer it; unclear code often needs a clearer name or comment |
| **nit** | A small preference | May ignore it |

Explain why a comment matters, and cite the rule ID when one applies, so the discussion is about the rule, not about taste. Keep nits few; a review that is mostly nits hides the comments that matter.

## REV-05 — Review in passes, from scope to detail

**Applies when:** reviewing a change · **Enforcement:** review · **Check:** the review covered scope before details.

Review in this order, and stop to report when an early pass fails, because later passes would be wasted:

1. **Scope:** does the change do what its requirement or plan says, and nothing more?
2. **Correctness and safety:** behavior, edge cases, errors, security, data and contracts.
3. **Design:** does it fit the architecture and local conventions without over- or under-engineering?
4. **Tests:** do they prove the behavior, and was none weakened ([TEST-08](../testing/core.md#test-08--never-weaken-a-test-to-make-a-change-pass))?
5. **Readability:** names, structure and comments.

For large tasks, review the plan before the code exists; it is the cheapest review there is.

## REV-06 — Never approve your own change

**Applies when:** approving a change for merge · **Enforcement:** tool · **Check:** branch protection requires approval from someone other than the author; required reviewers are set for sensitive areas.

The author of a change never approves it. A review by an AI agent can find problems, but it never replaces a human approval, and the human approver is accountable for what is merged. Sensitive areas (security, payments, data migrations, public contracts) require approval from their owners.

## REV-07 — Turn repeated review comments into rules

**Applies when:** a reviewer gives the same correction a second time · **Enforcement:** review · **Check:** the correction was added to the project's instructions or tooling.

When the same correction comes up twice, record it where it will prevent the third time: a check in the linter or pipeline if a tool can enforce it, otherwise a line in the project's agent instructions or contributing guide. When many projects need the same line, propose it as a handbook rule. This keeps review comments from repeating and the handbook small.
