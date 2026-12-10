# Roadmap to 1.0

This roadmap plans how the handbook grows from the current 0.x line into a complete 1.0. The maintainer decides the version number of each release; milestones are not tied to version numbers. Sources consulted are listed in [References](v0/references.md).

## Goal

Keep code quality high while reducing the effort, for humans and AI agents alike, spent on:

- **Reading** — an agent or engineer loads only the rules that apply to the project and the task.
- **Rework** — fewer review rounds caused by out-of-scope edits, style drift or unexpected changes.
- **Debate** — rules are explicit, citable and, where possible, checked by tools instead of reviewers.

Every milestone is judged against these three outcomes.

## Design decisions

### 1. Split into shared, backend and frontend parts

Shared rules hold everything that is true regardless of where code runs: principles, code style, security, testing, documentation and workflow. Backend and frontend parts hold only what is specific to them, and never repeat shared rules. Contracts that cross the boundary (API errors, retries, idempotency keys, pagination, time zones) live once in the shared part, with a short "backend side" and "frontend side" subsection, because both sides must agree.

### 2. Architecture styles are a structure plus optional patterns

Styles are not mutually exclusive. The handbook models them as two independent choices:

- **Structural style** (exactly one): monolith, modular monolith or microservices. On the frontend: single application or micro-frontends.
- **Patterns** (zero or more): event-driven communication, CQRS, event sourcing, sagas.

Each section follows the same outline: when it fits, boundaries and dependency rules, data ownership, communication, consistency and transactions, testing implications, signals that it is time to change, and anti-patterns. The handbook does not recommend a style for a project. It gives the rules that follow from the chosen one and asks that the choice be recorded in an architecture decision record. Everything stays independent of frameworks and programming languages.

### 3. Language- and framework-neutral core, optional stack notes

The core never depends on a language or framework. Existing stack-specific details (for example ORM execution strategies or a particular test database engine) move into optional **stack notes** (one file per stack), which a project loads only if it uses that stack.

### 4. Projects load only what applies

New settings select the relevant parts:

| Setting | Example | Effect |
| --- | --- | --- |
| `project.parts` | `["backend", "frontend"]` | Which part folders apply |
| `architecture.style` | `"modular-monolith"` | Which structural style section applies |
| `architecture.patterns` | `["event-driven", "cqrs"]` | Which pattern sections apply |
| `frontend.style` | `"single-app"` | Single application or micro-frontends |
| `stackNotes` | `["dotnet"]` | Which optional stack notes apply |

A project that has only a backend monolith never loads frontend, microservice or event-sourcing text.

### 5. Progressive disclosure for agents

A generated **rule index** (one line per rule: ID, imperative sentence, applies-when) is the only text an agent must read up front. Full rule text is read on demand by ID, and rationale is separate again. Target: rule index plus the selected chapters' rule cards for a typical project under about 8,000 tokens.

### 6. One rule format

Every rule uses the same short card:

- **Rule** — one imperative sentence.
- **Applies when** — the trigger, so readers can skip it quickly.
- **Do / Don't** — at most a few bullets, with a short neutral example where it helps.
- **Check** — how a reviewer, test or tool verifies it.
- **Enforcement** — `tool`, `review` or `judgment`.
- **Why** — kept short, or linked to a rationale page.

### 7. Prefer tools over prose

A rule checked by a formatter, linter, API linter, architecture test or CI job costs no reading and no review comment. Each rule's **Enforcement** field records whether a tool can check it, and the handbook links to tool-agnostic configuration guidance where possible.

### 8. Prevent unwanted changes explicitly

The most expensive review comments are about changes nobody asked for. Planned shared rules make the existing principles concrete: no drive-by edits, formatting-only changes in separate commits, no renames or moves without a task reason, generated files untouched, and a review comment taxonomy (blocking, suggestion, nit) so authors know what must change.

## Milestones

### M1 — Structure and format

- [ ] Reorganize `docs/v0/` into `shared/`, `backend/`, `frontend/`, `architecture/` and `testing/` folders. Rule IDs stay the same; only file paths change.
- [ ] Introduce the rule card format and convert existing rules.
- [ ] Add settings `project.parts`, `architecture.style`, `architecture.patterns`, `frontend.style` and `stackNotes`, with schema and example.
- [ ] Move stack-specific details into stack notes.
- [ ] Add reading paths to the overview: by role (author, reviewer, agent) and by project profile.
- [x] Add a references page.

### M2 — Testing

- [ ] Strategy: classify tests by size (resources used) and scope, not by ambiguous names; choose a test shape per project and record it.
- [ ] Rules: deterministic and isolated tests, test data, naming and structure, what each layer must test, regression tests for every bug fix, flaky-test handling, coverage as a signal not a target.
- [ ] Move the database test rules (DATA-05, DATA-06) into this part.
- [ ] Backend specifics: contract tests between services, integration tests against real dependencies, migration tests.
- [ ] Frontend specifics: behavior-oriented component tests, accessibility checks, visual regression where useful, end-to-end tests kept few.
- [ ] Possible setting: `testing.shape` (`pyramid` or `trophy`).

### M3 — Architecture styles

- [ ] Overview: how to choose, how to record the choice (architecture decision records), how to migrate between styles.
- [ ] Monolith, modular monolith (module boundaries, public module APIs, no shared tables across modules, dependency rules that can be tested), microservices (service boundaries, data ownership, synchronous versus asynchronous calls, versioning, sagas, observability).
- [ ] Patterns: event-driven (event notification versus event-carried state, ordering, duplicates, schema evolution), CQRS, event sourcing (immutable events, projections, snapshots, upcasting).
- [ ] Frontend structure: single application (layered or feature-sliced) and micro-frontends.

### M4 — Frontend part

- [ ] Structure and components, state and data fetching, consuming APIs (timeouts, retries with idempotency keys, error display), forms and validation.
- [ ] Accessibility (WCAG 2.2 level AA as default), performance (Core Web Vitals targets), internationalization and right-to-left layouts, frontend security (XSS, token storage, content security policy).

### M5 — Shared foundations

- [ ] Security baseline mapped to OWASP ASVS chapters.
- [ ] Observability: structured logs, correlation IDs, metrics, alerts.
- [ ] Configuration and secrets, dependency management, error handling across boundaries.
- [ ] Unwanted-change prevention rules and review comment taxonomy (design decision 8).
- [ ] Optional default error format based on RFC 9457 for projects without an established contract.

### M6 — Agent efficiency and adoption kit

- [ ] Generate the rule index (Markdown and JSON) from the chapters, with a CI check that it is current.
- [ ] Adoption kit: `AGENTS.md` template that points to the settings and the rule index, pull request template with the checklist, architecture decision record template.
- [ ] Handbook quality checks in CI: link and anchor check, settings schema validation, Markdown lint.
- [ ] Measure the token cost of each project profile's required reading and publish it.

### M7 — Pilot and 1.0

- [ ] Apply the handbook to at least one backend and one frontend project; record review comments that the handbook should have prevented.
- [ ] Close gaps, freeze rule IDs, and release 1.0.0 in a new `v1` folder, keeping `v0` unchanged.

## Measuring progress

| Measure | Target for 1.0 |
| --- | --- |
| Required reading for a typical project profile | About 8,000 tokens or less |
| Rules with a stated enforcement method | 100% |
| Rules enforceable by a tool that have a tool mapping | 100% |
| Pilot review comments about scope or style drift | Clearly lower than before adoption |
