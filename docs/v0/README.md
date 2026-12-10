# Software Engineering Handbook — version 0.3.0

This handbook is one set of guidelines for everyone who changes software: engineers, reviewers and AI agents. There is no separate edition for people or for agents. Everyone reads the same rules, applies them the same way and is reviewed against them.

## Who this is for

- **Engineers** making or reviewing a change.
- **AI coding and review agents** acting on a task. An agent follows this handbook exactly as a human contributor does. Where a rule says "ask" or "get approval", an agent asks the person who assigned the task.
- **Maintainers** of a project that adopts the handbook.

## How to use it

1. Read [Working principles](shared/working-principles.md) once. They apply to every change.
2. Read the project's `handbook.settings.json` ([Project settings](settings.md)). It records the tradeoffs the project chose, such as URL style, allowed HTTP methods, documentation location and languages, and comment policy. Without the file, the defaults apply.
3. Before a task, open the chapters that match what you are changing. Each rule has a stable ID (for example `API-03`) so it can be cited in reviews, commits and agent instructions.
4. Before you finish, walk through the [change workflow and review checklist](shared/change-workflow.md).

| Chapter | Read it when you change… |
| --- | --- |
| [Project settings](settings.md) | The tradeoffs a project selects; read it with the project's `handbook.settings.json` |
| [1. Working principles](shared/working-principles.md) | Anything |
| [2. Code style and structure](shared/code-style.md) | Any source code |
| [3. API design](backend/api-design.md) | Routes, HTTP methods, request/response contracts, API documentation |
| [4. Retries, idempotency and operation lifetime](shared/retries-and-idempotency.md) | Endpoints that clients may retry, long-running or side-effecting operations |
| [5. Data and persistence](backend/data-and-persistence.md) | Entities, IDs, queries, filters, connection configuration, database tests, stored content |
| [6. Integrations and payments](backend/integrations-and-payments.md) | External providers, provider messages, authorization ownership, paid fulfilment |
| [7. Documentation](shared/documentation.md) | Project documentation |
| [7a. Persian documentation](shared/persian-documentation.md) | Documentation written in Persian |
| [8. Change workflow and review checklist](shared/change-workflow.md) | Before every commit and handoff |
| [References](references.md) | External sources behind the handbook's structure and rules |

## Order of precedence

When guidance conflicts, apply it in this order:

1. **Correctness, security and data safety.** No rule here justifies a defect, a vulnerability or data loss.
2. **The task's explicit scope and the requester's explicit instructions.**
3. **Project-specific instructions** that a project documents for itself: its `handbook.settings.json`, then its own `AGENTS.md`, `CONTRIBUTING.md` or architecture notes.
4. **This handbook.**
5. **The surrounding code's established conventions**, for anything this handbook does not decide.

Report a material conflict instead of silently choosing one side.

## Wording

- **Must / must not**: a requirement. A departure needs an explicit reason in the change description.
- **Should / should not**: the default. Depart from it when the local context gives a concrete reason.
- **May**: allowed, not required.

## How a rule reads

Every rule has the same shape, so it can be scanned quickly:

- **Heading** — the rule ID and the rule itself as one imperative sentence.
- **Applies when** — the trigger. If it does not match your task, skip the rule.
- **Enforcement** — `tool` (a formatter, linter, test or CI job checks it), `test` (an automated test must prove it), `review` (a reviewer checks it) or `judgment` (it needs experience; reviewers discuss rather than block). Combinations are possible.
- **Check** — what a reviewer, test or tool verifies.
- **Body** — what to do and not do, examples, and a short reason.

## Versioning

The handbook uses semantic version numbers, but the site keeps **one folder per major version**:

- This folder, `v0`, holds the 0.x line. Every 0.x release updates it in place; the current release is `0.3.0`.
- When `1.0.0` is released, a new `v1` folder starts the 1.x line and `v0` stays available, unchanged, as the last 0.x release. Later major versions follow the same pattern.
- A project follows a major version through its folder and records the exact release in `handbookVersion` ([settings](settings.md)).
- Rule IDs are stable within a major version.

The [changelog](../CHANGELOG.md) holds the release notes and the changes waiting for the next release.
