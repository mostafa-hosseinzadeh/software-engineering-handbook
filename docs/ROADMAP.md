# Roadmap to 1.0

This roadmap plans how the handbook grows from the current 0.x line into a complete 1.0. The maintainer decides the version number of each release; milestones are not tied to version numbers. Sources consulted are listed in [References](v0/references.md).

## Goal

The handbook is a **software engineering** handbook, not only a coding guide. It covers the whole software development lifecycle, from the first idea to retiring a system, including the many steps that involve no code: requirements, planning, design decisions, release, operations, incidents and team practices.

Keep quality high across that lifecycle while reducing the effort, for humans and AI agents alike, spent on:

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
| `project.stage` | `"brownfield"` | Greenfield or brownfield behavior (design decision 13) |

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

The most expensive review comments are about changes nobody asked for. Shared rules ([REV](v0/shared/code-review.md)) make the existing principles concrete: no drive-by edits, formatting-only changes in separate commits, no renames or moves without a task reason, generated files untouched, and a review comment taxonomy (blocking, suggestion, nit) so authors know what must change.

### 9. Plan before code, and review against the plan

Non-trivial changes follow a short chain of committed artifacts: the intent (problem, outcome, constraints, open questions), a plan (files to change, order of work, tests that prove it), then the diff with its tests and the reviewed pull request. Reviewing a plan is cheap because no code exists yet; reviewing the diff against an accepted plan makes unrequested changes visible immediately. The size threshold, the location of these files and whether a spec step is needed become project settings, so small fixes stay lightweight.

### 10. Verify before claiming done

Authors, human or agent, run build, tests and lint before reporting a change as finished and include the actual output. A bug fix starts with a failing test that is committed first; the fix changes the code, not the test. The author of a change never approves it, and an agent's review findings never replace a human approval.

### 11. Turn repeated corrections into rules

When a reviewer gives the same correction twice, it becomes a line in the project's agent instructions; when many projects need the same line, it becomes a handbook rule or a tool check. This feedback loop is how the handbook stays small and still prevents recurring review comments.

### 12. Treat comprehension as part of quality

Cheap code generation moves the cost to verification and understanding. Every change must be explainable by its author, legacy code gets characterization tests before it is changed, and large migrations proceed in small reversible steps (for example the strangler fig pattern) instead of rewrites.

### 13. Use the handbook differently for each kind of work

How the handbook applies depends on two things that change at different speeds.

**Project stage** (`project.stage` setting, changes rarely) decides who sets the conventions:

| Stage | Who sets conventions | Emphasis |
| --- | --- | --- |
| `greenfield` | The handbook's defaults *are* the project's conventions, because there is no local code to follow yet. | Choose and record the architecture, set up formatters, linters, tests and CI gates before features, write the settings file and agent instructions on day one. |
| `brownfield` | The existing code's conventions win over handbook defaults ([GEN-03](v0/shared/working-principles.md#gen-03--follow-the-local-dialect-first)). Handbook defaults apply only where the code has no convention. | Learn before changing, preserve behavior and contracts, record gaps against the handbook as migration items instead of fixing them in passing. |

**Task type** (stated in each task request and plan, changes every task) decides which rules to read, what the change may and may not touch, which artifacts are required and what "done" means:

| Task type | May change | Must not change | Required before code | Done when |
| --- | --- | --- | --- | --- |
| Feature | Behavior described in the plan | Anything outside the plan | Intent and plan (above the size threshold) | Plan delivered, tests and docs updated |
| Bug fix | The defect | Unrelated code; no refactoring, renames or reformatting | A failing test that reproduces the bug | The test passes, the diff is minimal |
| Hotfix | The smallest change that restores service | Anything not needed to restore service | Incident reference | Service restored; a follow-up task records the proper fix |
| Refactoring | Structure | Observable behavior, public contracts, tests' expectations | Green tests covering the code; characterization tests if missing | Same tests pass before and after, refactoring commits separate from behavior changes |
| Maintenance | Dependencies, configuration, tooling | Application behavior | Release notes of what is upgraded | Build, tests and security checks pass; changelog updated |
| Modernization | One slice of a legacy area at a time | Behavior of slices not yet migrated | Characterization tests, migration plan with rollback | Each slice migrated and verified independently |
| Knowledge tasks | Nothing (documentation only) | Source, configuration, data | A question and, when open-ended, a time box | A written artifact with evidence and recommended next tasks |

Knowledge tasks (code comprehension, business documentation, research, evaluation, analysis, design and planning, prototype) produce a written artifact instead of a code change, share rules about evidence and time boxes, and often form the first phase of a change task.

Each task type gets a one-page **card** that lists its reading list (only the rule IDs that matter for that work), its allowed scope, its required artifacts, its done criteria and the review focus. An agent given a bug fix reads the bug-fix card and the rules it lists, not the whole handbook, which serves the token goal directly. Reviewers check the diff against the card: a bug fix that also renames variables is out of scope by definition.

### 14. Cover the whole lifecycle, not only code

Most of the cost and risk of software sits outside the code: unclear requirements, unplanned work, unrecorded decisions, risky releases, slow incident response and lost knowledge. Each lifecycle stage gets its own rules, written for whoever does that work (product owners, engineers, operators, reviewers or agents), and the stages connect through the artifacts they hand over: intent, requirements, plan, decision records, the change, release notes, runbooks, incident reports.

| Stage | What the handbook covers | Where | Status |
| --- | --- | --- | --- |
| Discovery and requirements | Elicitation, analysis, specification, validation and change control; acceptance criteria; non-functional requirements; traceability | [`lifecycle/`](v0/lifecycle/requirements.md) | Done (M3) |
| Planning and estimation | Breaking work down, sizing, dependencies, risks, definition of ready and definition of done | `lifecycle/`, [GEN-11](v0/shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually) | Done (M8) |
| Architecture and design | Design reviews, architecture decision records, threat modeling, privacy by design, diagrams | [`architecture/`](v0/architecture/README.md), `lifecycle/` | Decision records and architecture documents done (M4); design reviews and threat modeling done (M8) |
| UI and UX design | Prototyping at the right fidelity, prototyping tools and where prototypes live, validating with users | [`frontend/`](v0/frontend/ui-prototyping.md) | Done (UX-01 to UX-04, FE-03, FE-11) |
| Build | Code style, APIs, data, integrations | `shared/`, `backend/`, `frontend/` | Done (backend and frontend parts) |
| Test and quality assurance | Automated testing; exploratory testing, acceptance testing and sign-off | [`testing/`](v0/testing/README.md), `lifecycle/` | Done (M2, M8) |
| Review | Code review practice, review comment taxonomy | [`shared/`](v0/shared/code-review.md) | Done (M6) |
| Release and deployment | Versioning, release notes, environments, pipelines, feature flags, rollout and rollback, change approval | [`delivery/`](v0/delivery/README.md) | Done (M7); release management and user release notes done (M9) |
| Operations | Observability, service levels, alerting, on-call, runbooks, capacity and cost | [`operations/`](v0/operations/README.md) | Monitoring and observability done; on-call, runbooks done (M9) |
| Incidents | Incident response roles, communication, blameless post-incident reviews, follow-up actions | [`operations/`](v0/operations/incident-management.md) | Done (M9) |
| Maintenance and evolution | Technical debt management, dependency hygiene, deprecation, data retention, decommissioning | `lifecycle/`, [task cards](v0/work/README.md) | Done (M9) |
| Team practices | Communication in issues and pull requests, knowledge sharing, onboarding, decision making and escalation, responsible AI use | [`lifecycle/`](v0/lifecycle/team-practices.md) | Done (M8) |

The task cards grow with the lifecycle: non-code task types such as requirements writing, estimation, release, incident response and post-incident review get their own cards.

### 15. Requirements engineering comes first

Unclear requirements cause more rework than any coding style issue, for people and agents alike: an agent given a vague request fills the gaps with guesses. Every new task therefore starts from a written requirement, proportionate to its size, that is kept under version control:

- **Where:** in the repository that holds documentation (see decision 16), under a requirements folder, one file per requirement with a stable ID. Requirements are never only in chat messages or tickets that the code cannot reference.
- **What:** the problem and who has it, the goal, functional requirements with IDs, acceptance criteria written as testable examples, non-functional requirements (performance, security, privacy, accessibility, availability), constraints, assumptions, out of scope, and open questions.
- **Lifecycle:** elicitation (talking to stakeholders, observing, reading existing behavior), analysis (conflicts, gaps, feasibility), specification, validation (a review that checks each requirement is clear, testable and agreed), and change control (a changed requirement is a new revision with a reason, never a silent edit).
- **Traceability:** requirement IDs are referenced from plans, commits, tests and release notes, so anyone can answer "why does this code exist?" and "is this requirement implemented and tested?".
- **Proportion:** a one-line bug report with reproduction steps is a valid requirement for a bug fix; a new feature needs the full structure. The [task cards](v0/work/README.md) state what each task type needs.

### 16. Know where everything lives

The `repositories` setting records whether backend, frontend and documentation share one repository or live in separate ones. The handbook then states where each artifact belongs, so nobody has to guess:

| Artifact | Lives in |
| --- | --- |
| Requirements, plans, decision records, project documentation | The documentation repository (which may be the backend repository) |
| Database schema, migrations, seed and reference data, schema test scripts | The backend repository, always, next to the code that depends on them |
| API descriptions (for example OpenAPI) | The repository of the service that provides the API |
| Frontend code and its tests | The frontend repository |

When repositories are separate, changes that span them are linked by requirement ID and released in a documented order.

### 17. Diagrams and settings live with the code

Architecture is drawn with the C4 model and design with a small subset of UML, as text diagrams (Mermaid by default) committed next to the documentation they belong to ([DOC-07](v0/shared/documentation.md#doc-07--draw-architecture-with-c4-and-design-with-uml-as-text)). The models are fixed, so every project reads the same way; only the notation is a setting, because tooling differs. Image-only diagrams are not allowed as sources: they cannot be reviewed as diffs, and agents cannot read or update them.

Each repository carries its own `handbook.settings.json` in its root. Two gaps remain: values shared by several repositories are copied (risk of drift), and a repository with several codebases has only one file. Both are planned as settings inheritance (an `extends` reference to a shared file) and per-folder settings files where the nearest one wins.

### 18. Agents challenge, act and collaborate by explicit policy

How far an agent may go, and how loudly it should disagree, are project decisions, not agent habits. They become settings, each backed by a rule, and are enforced by the agent tool's permissions, branch protection and the pipeline, because a settings file alone is advisory (decision 7).

- **Challenge.** An agent that sees a better solution than the one requested says so **before** implementing: the concern, the alternative, the trade-off and a recommendation, in one short block, shown to the user in the conversation and repeated in the pull request description so it is not lost in unattended runs. The setting chooses which concerns are raised (`blocking-only`, `significant` as the default, or `all`). Concerns about correctness, security, data loss and legal obligations are always raised, whatever the setting. Once the person decides, the agent follows the decision, records significant ones (a decision record for architecture), and does not raise the same point again.
- **Autonomy.** Defined by actions, not by a vague level: `advise` (read and propose only), `implement` (edit, run checks and commit locally) or `deliver` (also push a branch and open a pull request). Merging, deploying and touching production stay with people at every level. A separate list names changes that always need approval first, such as new dependencies, schema changes, public API changes, security-sensitive code, deleting files, calls to external services and scope changes.
- **Collaboration.** The handbook does not prescribe a number of agents or name tool-specific skills: those change with every tool and model release, and several agents cost several times the tokens of one, while most coding work is hard to split without conflicts. It defines **roles** and **topologies** instead. Roles (implementer, reviewer, tester, researcher, documenter) are tied to the task cards and state what each role may change. Topologies are `single` (default), `author-reviewer` (a second agent with a fresh context reviews the change; cheap and effective) and `lead-workers` (a lead splits independent subtasks with non-overlapping files, for research or multi-repository work). Agents hand work to each other through the same artifacts people use: requirement, plan, change, review notes.
- **Human interaction.** Checkpoints say where an agent stops for a person (by default: unclear requirements, the plan of a large task, and before merge). Between checkpoints, an agent asks only when the answer changes the outcome; otherwise it makes a reasonable assumption and states it. Every handoff ends with the same report: what was done, how it was verified, what was not done, risks, and decisions needed. People stay accountable for what is merged.

### 19. User documentation is part of the product

Project documentation ([DOC](v0/shared/documentation.md)) is written for the people who build and run the system. **User documentation** (help pages, guides, release notes for users, frequently asked questions) is written for the people who use it, and changes whenever user-visible behavior changes. A developer can therefore tell an agent "update the user documentation" and the settings say exactly what that means:

- **Format:** Markdown (default), AsciiDoc or HTML files; PDF documents; or rows in database tables for help that the application shows and administrators may edit. Text formats are the source of truth wherever possible; PDF and HTML are generated from them instead of edited by hand, so changes can be reviewed as diffs.
- **Location:** kept in the backend repository by default, next to the behavior they describe, so code and user documentation change in the same commit. Database-held documentation is versioned there too, as seed or migration data ([database change management](#m6--shared-engineering-foundations-done)).
- **Serving:** optionally served by the application itself (a help endpoint or in-app help pages), when the developer selects it; otherwise published separately.
- **Languages:** the same languages as `documentation.languages` unless the project sets its own.

### 20. Delivery is configured per part

Branching, versioning and delivery are where backend and frontend differ most, so each part has its own options, with shared defaults:

| Concern | Backend | Frontend |
| --- | --- | --- |
| What is released | A service or application, often with database migrations and a public API | Static files or an application bundle; for mobile apps, a store release |
| Compatibility | Database changes in expand-then-contract steps; APIs never break consumers | Must work with the backend versions that are live at the same time; mobile apps live on in old versions for months |
| Rollback | Code rolls back; data does not, so migrations must allow it | Switch back to the previous build; caches and service workers must not keep a broken version alive |
| Versioning | Semantic versions for APIs and libraries; a build or release number for deployed services | A build number or calendar version shown in the interface; semantic versions for shared component libraries |

The settings choose, per part:

- **Branching strategy:** `trunk-based` (default: short-lived branches merged daily, unfinished work behind feature flags), `github-flow` (feature branches merged to main and deployed from main), `gitflow` (develop and release branches, for scheduled releases of versioned products), or `release-branches` (main plus a maintained branch per supported release). Also the branch naming pattern (for example `<type>/<requirement ID>-<short-title>`), the merge method (squash, rebase or merge commit) and the maximum branch age.
- **Versioning:** `semver` (default), `calver` or `build-number`; where the version comes from (Git tags or a file); the commit message convention (`conventional` or free form); and whether the changelog is written by hand or generated.
- **DevOps:** the pipeline stages and gates every change passes (build, static checks, tests by size, security scans, packaging), environments and how a build is promoted through them (the same artifact in every environment), deployment mode (`continuous-deployment` or `continuous-delivery` with a manual approval), rollout strategy (`rolling`, `blue-green`, `canary` or `recreate`; for frontends, atomic switch of static files), feature flags, and infrastructure as code.

When backend and frontend live in separate repositories, the plan also covers the order of releases for changes that span them (backend first, with additive changes) and a record of which versions work together.

## Milestones

### M1 — Structure and format (done)

- [x] Reorganize `docs/v0/` into `shared/` and `backend/` folders, with placeholder pages for `frontend/`, `architecture/` and `testing/`. Rule IDs stay the same; only file paths change.
- [x] Introduce the rule card format: every rule has a one-line header stating when it applies, how it is enforced and how it is checked.
- [x] Add settings `project.stage`, `project.parts`, `architecture.style`, `architecture.patterns`, `frontend.style` and `stackNotes`, with schema and example.
- [x] Make the core stack-neutral and move .NET details into a stack note.
- [x] Add reading paths to the overview: by role, project stage and task type.
- [x] Add [kinds of work](v0/work/README.md): greenfield and brownfield guidance, rules WORK-01 to WORK-06, and a card for each change task and knowledge task.
- [x] Add GEN-10 (right-sized solutions) and GEN-11 (plan large tasks, implement gradually).
- [x] Add a references page.
- [x] Task request and plan templates that state the task type ([adoption kit](v0/adoption/README.md)).

### M2 — Testing (done)

- [x] Strategy: classify tests by size and scope, not by ambiguous names; choose a test shape per part and record it in the `testing.shape` setting.
- [x] Core rules: behavior over implementation, deterministic and isolated tests, synthetic test data, structure and naming, test doubles at boundaries, never weakening tests, regression tests for every bug fix, characterization tests, flaky-test handling, coverage as a signal, when to run each size.
- [x] Move the database test rules into this part (now TEST-26 and TEST-27).
- [x] Backend specifics: domain logic, integration with real dependencies, contracts, API behavior, migrations, asynchronous processing.
- [x] Frontend specifics: user-facing component tests, network fakes and UI states, accessibility, end-to-end journeys, visual regression, localization and right-to-left layouts.

### M3 — Requirements engineering (done)

- [x] A `lifecycle/` part with a requirements chapter covering elicitation, analysis, specification, validation and change control (REQ-01 to REQ-09, design decision 15).
- [x] Requirement template: ID, status, owner, problem, goal, functional requirements, acceptance criteria as examples, non-functional requirements, constraints, assumptions, out of scope, open questions, revision history.
- [x] Requirement quality rules and a review checklist.
- [x] Storage and naming: one file per requirement in the documentation repository, IDs such as `R-0042`, and item IDs such as `R-0042.AC-3` cited from plans, commits, tests and release notes.
- [x] Proportionate requirements: a "requirement" line on every task card, and a requirements-writing card.
- [x] Non-functional requirements catalog with example targets and how each is checked.
- [x] Settings `requirements.path` and `requirements.idPrefix`.

### M4 — Architecture styles (done)

- [x] Overview: choosing a style, decision records, the simplest structure that meets the requirements, dependency rules checked by tools, gradual architecture changes (ARCH-01 to ARCH-05).
- [x] Templates: decision record, and an architecture document based on a trimmed arc42 structure with C4 views.
- [x] Monolith (MONO), modular monolith (MOD: module boundaries, public interfaces, data ownership, acyclic dependencies, transactions inside one module), microservices (MSVC: service boundaries, data ownership, protected synchronous calls, compatible contracts, no distributed transactions, independent delivery, tracing).
- [x] Patterns: event-driven (EVT: kinds of events, envelope, outbox, idempotent consumers, schema evolution, event catalog), CQRS, event sourcing (ES: immutable events, concurrency, projections, upcasting, snapshots, personal data), sagas.
- [x] Frontend structure: single application organized by feature, and micro-frontends (FE-01 to FE-06).

### M5 — Frontend part (done)

- [x] UI and UX prototyping: fidelity, tool and location settings (`frontend.prototyping`), prototypes kept out of production, validation with users.
- [x] Structure: feature-based organization, presentation separate from data access, shared design system, micro-frontends (FE-01 to FE-06).
- [x] Components and state, including design tokens as the single source of visual values (FE-07 to FE-11).
- [x] Consuming APIs and forms: timeouts, safe retries with idempotency keys, no double submit, every data state, client and server validation (FE-12 to FE-16).
- [x] Accessibility (WCAG 2.2 level AA by default) and internationalization with right-to-left layouts (FE-17 to FE-21).
- [x] Performance (Core Web Vitals budgets) and frontend security: cross-site scripting, token storage, content security policy, third-party code (FE-22 to FE-26).

### M6 — Shared engineering foundations (done)

- [x] Security baseline mapped to OWASP ASVS 5.0 chapters ([SEC-01 to SEC-07](v0/shared/security.md)) and the `security.asvsLevel` setting.
- [x] Configuration and secrets, dependency management ([CONF and DEP](v0/shared/configuration-and-dependencies.md)), error handling across boundaries ([ERR](v0/shared/error-handling.md)).
- [x] Database change management in the backend repository ([DBC-01 to DBC-07](v0/backend/database-changes.md)).
- [x] Background jobs chapter ([JOB-01 to JOB-09](v0/backend/background-jobs.md)), the `backend.jobs.hosting` setting, and an optional rolling job statistics table (`backend.jobs.statistics`).
- [x] Caching chapter ([CACHE-01 to CACHE-07](v0/backend/caching.md)) and the `backend.caching.layers` setting.
- [x] Logging chapter ([LOG-01 to LOG-07](v0/backend/logging.md)) and the `backend.logging.sinks` setting.
- [x] Unwanted-change prevention rules and review comment taxonomy ([REV-01 to REV-07](v0/shared/code-review.md), design decision 8).
- [x] Optional default error format based on RFC 9457 for projects without an established contract (`api.errorFormat`).
- [x] Delivery workflow: requirement, plan, change and review, plan settings, verification before "done" ([FLOW-04 and FLOW-05](v0/shared/change-workflow.md), design decisions 9 and 10).
- [x] Refactoring and legacy modernization chapter ([REF-01 to REF-06](v0/shared/refactoring-and-modernization.md), design decision 12).

### M7 — Delivery: branching, versioning and DevOps (done)

- [x] Branching: four strategies, short-lived branches, naming, protected main line, merge method, agents' branches ([BR-01 to BR-06](v0/delivery/branching.md), design decision 20).
- [x] Versioning: schemes, breaking changes per artifact, version source and tags, commit conventions, changelogs ([VER-01 to VER-05](v0/delivery/versioning.md)).
- [x] Pipelines and deployment: gates, build once and promote, deployment modes, rollout strategies and rollback, feature flags, infrastructure as code ([CD-01 to CD-06](v0/delivery/pipelines-and-deployment.md)).
- [x] Backend and frontend specifics, and coordinating releases across repositories (CD-07 to CD-09).
- [x] Settings per part: `delivery.<part>.branching`, `delivery.<part>.versioning`, `delivery.<part>.deployment`.
- [x] Release task card.

### M8 — Lifecycle: from idea to plan (done)

- [x] Planning and estimation: slices, estimates with ranges, dependencies and risks, definitions of ready and done, re-planning ([PLAN-01 to PLAN-06](v0/lifecycle/planning-and-estimation.md)) and the `planning.estimationUnit` setting.
- [x] Design reviews, threat modeling and privacy by design ([DES-01 to DES-04](v0/lifecycle/design-reviews.md), with [SEC-07](v0/shared/security.md#sec-07--threat-model-significant-changes)).
- [x] Manual quality assurance: exploratory testing, acceptance and sign-off ([QA-01 to QA-04](v0/lifecycle/quality-assurance.md)).
- [x] Team practices: issues, status updates, knowledge sharing and onboarding, decisions and escalation, responsible use of AI tools ([TEAM-01 to TEAM-05](v0/lifecycle/team-practices.md)).
- [x] Task card for estimation.

### M9 — Lifecycle: release, operations and retirement (done)

- [x] Release management: approval by risk, release timing and communication ([RM-01 to RM-03](v0/lifecycle/release-management.md)).
- [x] Monitoring and observability ([OBS-01 to OBS-08](v0/operations/monitoring-and-observability.md)) with alert channels and messenger bots (`operations.alerting`).
- [x] On-call, escalation, runbooks and recovery rehearsals ([OPS-01 to OPS-04](v0/operations/on-call-and-runbooks.md)).
- [x] Incident management: severity levels, roles, restoring service first, communication, blameless reviews, tracked follow-up actions ([INC-01 to INC-06](v0/operations/incident-management.md)).
- [x] Evolution and retirement: debt register, platform currency, deprecation, data retention, retiring systems ([EVO-01 to EVO-05](v0/lifecycle/evolution-and-retirement.md)).
- [x] User documentation ([UDOC-01 to UDOC-06](v0/shared/user-documentation.md)) with its settings.
- [x] Task cards for incident response, post-incident review and user documentation updates.

### M10 — Agent efficiency and adoption kit

- [x] Generate the rule index ([Markdown](v0/rule-index.md) and [JSON](v0/rule-index.json)) from the chapters with `tools/handbook.py`, with a CI check that it is current.
- [x] Handbook [cheatsheet](v0/cheatsheet.md): one page, printable, generated from the chapters like the rule index: each rule's ID and one-line summary grouped by part, the task types with what each may change, the settings with their defaults, the review checklist in short form, and the order of precedence. For people it is a quick reminder; for agents it is the cheapest starting point, from which they open full rules by ID only when needed.
- [x] [Adoption kit](v0/adoption/README.md): `AGENTS.md` template that points to the settings and the rule index, with a "corrections" section for repeated mistakes; review guide template (review passes, blocking versus nit, nit cap); pull request template with the checklist; intent and plan templates; architecture decision record template.
- [x] [Task request templates](v0/adoption/templates/task-requests.md) for common work (feature, bug fix, refactoring, investigation), so requests to agents state scope, constraints and done criteria up front.
- [x] Guidance on turning must-hold rules into [automated gates](v0/adoption/automated-gates.md) (GATE-01 to GATE-04) (pre-commit checks, agent hooks, CI), since written instructions are advisory.
- [x] Evaluation method for projects ([EVAL-01 to EVAL-03](v0/adoption/evaluations.md)).
- [x] Handbook evaluations: a small set of real tasks run whenever rules or templates change, to check that agents following the handbook still produce in-scope, in-style changes. First run and results: [evaluation results](evaluations.md).
- [x] Handbook quality checks in CI: generated pages current, unique rule IDs with card lines, link and anchor check, settings validation against the schema.
- [x] Markdown lint in CI (built into `tools/handbook.py check`).
- [x] Measure the token cost of each project profile's required reading and publish it ([reading cost](v0/reading-cost.md)).
- [x] A [compact rule index](v0/rule-index-compact.md) under the 8,000-token target of design decision 5 (about 5,500 tokens; see [reading cost](v0/reading-cost.md)).

### M11 — Working with agents: challenge, autonomy and collaboration (done)

- [x] Rules for challenging decisions ([AGT-01 to AGT-03](v0/agents/challenge-and-autonomy.md)): when to raise a concern, the concern block format, where it is shown (conversation and pull request), the always-raised categories, and not re-raising decided points. Setting `agents.challenge` (`blocking-only`, `significant`, `all`).
- [x] Rules for autonomy ([AGT-04](v0/agents/challenge-and-autonomy.md#agt-04--act-only-within-the-configured-autonomy)): the three action levels and the actions that always stay with people. Settings `agents.autonomy` (`advise`, `implement`, `deliver`) and `agents.approvalRequiredFor` (list of change types).
- [x] Roles and topologies ([AGT-06 to AGT-08](v0/agents/collaboration.md)): role definitions linked to task cards, the `single`, `author-reviewer` and `lead-workers` topologies with when each pays off, and handoff artifacts. Settings `agents.topology` and `agents.maxParallel`.
- [x] Human interaction ([AGT-09 to AGT-11](v0/agents/collaboration.md#agt-09--stop-at-the-configured-checkpoints)): default checkpoints, ask-or-assume rule, the standard handoff report. Setting `agents.checkpoints`.
- [x] Guidance ([AGT-05](v0/agents/challenge-and-autonomy.md#agt-05--enforce-autonomy-with-permissions-branch-protection-and-gates)) for mapping these settings onto agent tool permissions, branch protection and pipeline gates.
- [x] Export the task cards and roles as [agent skills](v0/adoption/skills.md) in common tool formats, generated from the handbook rather than written by hand.
- [x] Settings inheritance ([SET-02, SET-03](v0/settings.md#set-02--share-common-settings-with-extends)) (`extends` a shared settings file; objects merge, lists replace) and per-folder settings for repositories with several codebases (nearest file wins).

### M11b — Tool guides, diagrams and user-level setup (done)

- [x] [Workflow diagrams](v0/workflow.md): where instructions come from, request to merged change, person and agent, the lifecycle, agent topologies.
- [x] [A generic setup prompt](v0/adoption/ai-tools.md) that asks any AI tool how to apply the handbook at user and project level, replacing per-tool guides; [models and providers](v0/adoption/models-and-providers.md) (DeepSeek, OpenRouter with Meta Muse models and BYOK, on-premises and air-gapped).
- [x] [User-level setup](v0/adoption/user-level-setup.md) and [SET-04](v0/settings.md#set-04--keep-personal-defaults-in-a-user-level-settings-file): personal defaults for every project, overridden by project settings.

### M12 — Pilot and 1.0

- [ ] Apply the handbook to at least one backend and one frontend project, through at least one full cycle from requirements to release; record review comments that the handbook should have prevented.
- [ ] Close gaps and freeze rule IDs and settings. The maintainer decides when to release 1.0.0 in a new `v1` folder, keeping `v0` unchanged. Until then, no backward compatibility is kept.

## Measuring progress

| Measure | Target for 1.0 |
| --- | --- |
| Required reading for a typical project profile | About 8,000 tokens or less |
| Rules with a stated enforcement method | 100% |
| Rules enforceable by a tool that have a tool mapping | 100% |
| Pilot review comments about scope or style drift | Clearly lower than before adoption |
| Changes merged after the first implementation pass | Rising during the pilot |
| Merged diffs that match their accepted plan | Most non-trivial changes |
| The same correction given twice without becoming a rule | Zero |
| Reading needed for a single task through its mode card | Well below the project's full required reading |
