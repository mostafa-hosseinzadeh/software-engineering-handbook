# Changelog

Release notes for the handbook. Changes waiting for the next release are listed under **Unreleased**. The site keeps one folder per major version, holding that major version's latest release: `v0` for 0.x.

## Unreleased

- GEN-10 (new): fit the solution to the problem, avoiding both over-engineering and over-simplification.
- Group chapters into `shared/` and `backend/` folders; rule IDs are unchanged, page links change.
- Make the core chapters independent of language, framework and database; move .NET specifics into an optional [stack note](v0/stacks/dotnet.md).
- Settings: add `project.stage` (greenfield or brownfield), `project.parts`, `architecture.style`, `architecture.patterns`, `frontend.style` and `stackNotes`.
- Add kinds of work: project stage guidance, rules WORK-01 to WORK-06, and cards for change tasks (feature, bug fix, hotfix, refactoring, maintenance, modernization).
- Add knowledge-task cards: code comprehension, business documentation, research, evaluation, analysis, design and planning, prototype.
- Give every rule a card header: when it applies, how it is enforced and how it is checked.
- Rewrite the overview with reading paths by role, project stage and task type; add placeholder pages for the planned frontend, architecture and testing parts; update the home page.
- GEN-11 (new): plan large tasks and implement them gradually in small, complete steps.
- Add a references page listing the external sources behind the handbook's structure and rules, including AI-native delivery and modernization sources.
- Add a roadmap to 1.0: shared, backend and frontend parts, architecture styles, testing, an AI-native delivery lifecycle, refactoring and modernization, ways of using the handbook per project stage and task type, and lower reading cost for agents.

## 0.3.0 — 2026-12-10

- Expand the site home page: why the handbook exists, what each chapter covers, how to adopt it in a project, how versions work and how to contribute.

## 0.2.0 — 2026-12-10

Initial release: one set of software engineering guidelines for humans and AI agents alike, with no separate edition for agents.

### Contents

- **Working principles** (GEN): preserve behavior, stay in scope, follow the local dialect, treat missing evidence as uncertainty, ask before departing from a requirement, report honestly, protect secrets.
- **Code style and structure** (CODE): visible business sequences, explicit validation, natural use of loops, queries and fluent APIs, preserved result vocabulary and save ownership, helper and class boundaries, exception handling, local naming and formatting, test conventions, and code comments.
- **API design** (API): URL style and length, allowed HTTP methods with approval for others, project and version route prefix, error contracts, sorting, development-only API documentation, local-testing inputs, authorization and response metadata.
- **Retries, idempotency and operation lifetime** (REL): correlating retried attempts, atomic claims before side effects, replaying outcomes through the retry window, keeping accepted work alive, and choosing a workaround.
- **Data and persistence** (DATA): ID allocation, modification metadata and default list order, date-only filter boundaries, a single application connection, independent database test modes, a complete read-only schema test script, and keeping image content out of databases.
- **Integrations and payments** (INT): shared provider and validation messages, a single owner for authorization checks, and no paid fulfilment without a verified payment.
- **Documentation** (DOC) and **Persian documentation** (FA): documentation location and synchronization, resumable reviews, evidence-based writing, languages, and Persian tone, typography, numbers, dates and layout.
- **Change workflow** (FLOW): preparation, commit hygiene, handoff, and a review checklist.

### Project settings

A project records its tradeoffs in `handbook.settings.json`, using the provided example and JSON schema:

- `api.urlStyle` (`short` or `long`) and `api.maxUrlLength` (default 79).
- `api.allowedHttpMethods` (default `GET` and `POST`).
- `documentation.location` (default `same-repository`), `documentation.path` and `documentation.separateRepositorySuffix`.
- `documentation.languages` (primary first, default `en`).
- `codeComments.language` and `codeComments.policy`.
