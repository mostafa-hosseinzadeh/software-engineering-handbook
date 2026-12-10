# 1. Working principles

These principles apply to every change, by every contributor.

## GEN-01 — Preserve behavior unless the task changes it

Preserve correctness, security, compatibility and existing observable behavior: validation order, error codes and messages, state transitions, payment states, transaction and save ownership, public names, routes and serialized contracts. Change behavior only where the task requires it, and say so in the change description.

## GEN-02 — Stay within the authorized scope

Refactor only within the task. Do not turn an ordinary change into a repository-wide style conversion, a modernization or an architecture redesign. Do not reformat surrounding code to demonstrate compliance with this handbook. If you find an unrelated problem, report it rather than fixing it silently.

## GEN-03 — Follow the local dialect first

Before writing code, read the component you are changing and one or two comparable methods nearby. Match their result types, error vocabulary, helper boundaries, naming, formatting and test idioms. Projects, and components within a project, legitimately differ. Copying a pattern from another project can change behavior.

## GEN-04 — Missing evidence is uncertainty, not permission

When neither this handbook nor the surrounding code decides a question, choose the most conservative option that fits the local code and state the assumption. Do not invent a project convention, a contract, a configuration value or a business rule to fill a gap.

## GEN-05 — Prefer evidence over automatic transformations

A familiar, slightly longer implementation is often better than a concise alternative. Before replacing a statement sequence with a pipeline, a branch with a ternary, a loop with a higher-order call, a method with a new abstraction, or a named result with an inline return, compare it with the existing method family. Rarity of a construct is not a prohibition, and an analyzer suggestion is not a task requirement.

## GEN-06 — Ask before departing from a "must"

When a rule requires approval (for example [API-02](03-api-design.md#api-02--use-the-allowed-http-methods-obtain-approval-for-others)), ask the person responsible for the task before implementing the departure. Show the concrete proposal and the precedent. Approval already given for the specific task covers it; do not ask again. Precedent alone is not approval.

## GEN-07 — Report honestly

Report what was actually done and verified. A test passed only if it ran and passed. A coverage number exists only if it was measured. List skipped checks, unverified assumptions, remaining gaps and any departure from this handbook with its concrete reason.

## GEN-08 — Protect secrets and sensitive data

Never commit credentials, connection strings with secrets, tokens or production data. Do not log credentials or sensitive request bodies. Diagnostics, reports and documentation must identify targets without exposing secrets or row data.

## GEN-09 — Keep guidance self-contained

Documentation and instructions should be usable without access to private systems. When a guideline depends on external material, include the relevant content locally with its source rather than only linking to it.
