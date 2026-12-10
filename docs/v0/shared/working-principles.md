# Working principles

These principles apply to every change, by every contributor.

## GEN-01 — Preserve behavior unless the task changes it

**Applies when:** every change · **Enforcement:** review · **Check:** the diff changes no behavior or contract the task did not ask for.

Preserve correctness, security, compatibility and existing observable behavior: validation order, error codes and messages, state transitions, payment states, transaction and save ownership, public names, routes and serialized contracts. Change behavior only where the task requires it, and say so in the change description.

## GEN-02 — Stay within the authorized scope

**Applies when:** every change · **Enforcement:** review · **Check:** every changed line traces to the task.

Refactor only within the task. Do not turn an ordinary change into a repository-wide style conversion, a modernization or an architecture redesign. Do not reformat surrounding code to demonstrate compliance with this handbook. If you find an unrelated problem, report it rather than fixing it silently.

## GEN-03 — Follow the local dialect first

**Applies when:** changing existing code · **Enforcement:** review · **Check:** new code reads like its neighbors.

Before writing code, read the component you are changing and one or two comparable methods nearby. Match their result types, error vocabulary, helper boundaries, naming, formatting and test idioms. Projects, and components within a project, legitimately differ. Copying a pattern from another project can change behavior.

## GEN-04 — Missing evidence is uncertainty, not permission

**Applies when:** neither the handbook nor the code decides a question · **Enforcement:** review · **Check:** assumptions are stated in the change description.

When neither this handbook nor the surrounding code decides a question, choose the most conservative option that fits the local code and state the assumption. Do not invent a project convention, a contract, a configuration value or a business rule to fill a gap.

## GEN-05 — Prefer evidence over automatic transformations

**Applies when:** replacing working code with a different expression · **Enforcement:** review · **Check:** each rewrite has a task reason.

A familiar, slightly longer implementation is often better than a concise alternative. Before replacing a statement sequence with a pipeline, a branch with a ternary, a loop with a higher-order call, a method with a new abstraction, or a named result with an inline return, compare it with the existing method family. Rarity of a construct is not a prohibition, and an analyzer suggestion is not a task requirement.

## GEN-06 — Ask before departing from a "must"

**Applies when:** a rule requires approval · **Enforcement:** review · **Check:** the approval is recorded before the departure is implemented.

When a rule requires approval (for example [API-02](../backend/api-design.md#api-02--use-the-allowed-http-methods-obtain-approval-for-others)), ask the person responsible for the task before implementing the departure. Show the concrete proposal and the precedent. Approval already given for the specific task covers it; do not ask again. Precedent alone is not approval.

## GEN-07 — Report honestly

**Applies when:** reporting any result · **Enforcement:** review · **Check:** reported checks match their actual output.

Report what was actually done and verified. A test passed only if it ran and passed. A coverage number exists only if it was measured. List skipped checks, unverified assumptions, remaining gaps and any departure from this handbook with its concrete reason.

## GEN-08 — Protect secrets and sensitive data

**Applies when:** every change, commit, log and report · **Enforcement:** tool + review · **Check:** secret scanning passes; no sensitive data in logs or reports.

Never commit credentials, connection strings with secrets, tokens or production data. Do not log credentials or sensitive request bodies. Diagnostics, reports and documentation must identify targets without exposing secrets or row data.

## GEN-09 — Keep guidance self-contained

**Applies when:** writing guidance or documentation · **Enforcement:** review · **Check:** the text is usable without access to private systems.

Documentation and instructions should be usable without access to private systems. When a guideline depends on external material, include the relevant content locally with its source rather than only linking to it.

## GEN-10 — Fit the solution to the problem: neither over-engineered nor over-simplified

**Applies when:** designing any solution · **Enforcement:** judgment · **Check:** the reviewer can name the requirement behind each part and no known case that breaks it.

Build the simplest solution that meets **all** known requirements, including the non-functional ones (correctness, security, performance, reliability, maintainability), and no more.

**Over-engineering** adds cost the problem does not need. Avoid:

- abstractions, extension points or configuration for cases nobody has asked for;
- generic frameworks, base classes or plugin systems built for a single use;
- design patterns, layers or distribution (extra services, queues, caches) without a present need;
- optimizing before measuring.

**Over-simplification** leaves out what the problem does need. Avoid:

- handling only the happy path while ignoring known error, boundary, concurrency or retry cases;
- hard-coding values or behavior that are already known to vary;
- skipping validation, authorization, tests or documentation that the change requires;
- copying a solution that worked elsewhere without checking that its assumptions hold here.

Heuristics:

- Design for today's requirements and for change that has concrete evidence (a planned feature, a known second use). Keep the code easy to change rather than predicting the future.
- Extract an abstraction when the third real use appears, not the first.
- State the main tradeoff in the plan or change description: what was deliberately left out and why.
- Reviewers ask two questions: "Which requirement needs this?" (over-engineering) and "Which known case breaks this?" (over-simplification).

## GEN-11 — Plan large tasks and implement them gradually

**Applies when:** a task is large (see the rule) · **Enforcement:** review · **Check:** an accepted plan exists and each commit matches one step.

A task is **large** when any of these holds: it touches several components or many files, changes a public contract or a database schema, cannot be reviewed comfortably as one change, takes more than about a day, or starts with open questions. For a large task:

1. **Plan before code.** Write a short plan and get it accepted by the person responsible for the task. The plan states the goal, what is in and out of scope, the ordered steps, how each step is verified, risks with their rollback, and open questions.
2. **Make each step small and complete.** Every step is independently reviewable, leaves the system building, tested and working, and is committed on its own. Do not mix steps or slip unplanned work into one.
3. **Keep the plan current.** Record progress, deviations and new findings in the plan as you go, so the work can be resumed by anyone, including an agent starting with a fresh context.
4. **Re-plan when assumptions break.** When a step reveals that the plan is wrong, stop, update the plan and get it accepted again instead of improvising a larger change.

Review each step against the plan: a diff that does more than its step is out of scope. Small, well-understood tasks do not need a written plan.
