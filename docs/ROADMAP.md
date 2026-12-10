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

The most expensive review comments are about changes nobody asked for. Planned shared rules make the existing principles concrete: no drive-by edits, formatting-only changes in separate commits, no renames or moves without a task reason, generated files untouched, and a review comment taxonomy (blocking, suggestion, nit) so authors know what must change.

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
| Planning and estimation | Breaking work down, sizing, dependencies, risks, definition of ready and definition of done | `lifecycle/`, [GEN-11](v0/shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually) | Partly done |
| Architecture and design | Design reviews, architecture decision records, threat modeling, privacy by design, diagrams | [`architecture/`](v0/architecture/README.md), `lifecycle/` | Decision records and architecture documents done (M4); design reviews and threat modeling planned (M8) |
| UI and UX design | Prototyping at the right fidelity, prototyping tools and where prototypes live, validating with users | [`frontend/`](v0/frontend/ui-prototyping.md) | Done (UX-01 to UX-04, FE-03, FE-11) |
| Build | Code style, APIs, data, integrations | `shared/`, `backend/`, `frontend/` | Done (backend and frontend parts) |
| Test and quality assurance | Automated testing; exploratory testing, acceptance testing and sign-off | [`testing/`](v0/testing/README.md), `lifecycle/` | Automated testing done; the rest planned (M8) |
| Review | Code review practice, review comment taxonomy | `shared/` | Partly done (checklist); planned (M6) |
| Release and deployment | Versioning, release notes, environments, pipelines, feature flags, rollout and rollback, change approval | `delivery/` | Planned (M7) |
| Operations | Observability, service levels, alerting, on-call, runbooks, capacity and cost | `lifecycle/` | Planned (M9) |
| Incidents | Incident response roles, communication, blameless post-incident reviews, follow-up actions | `lifecycle/` | Planned (M9) |
| Maintenance and evolution | Technical debt management, dependency hygiene, deprecation, data retention, decommissioning | `lifecycle/`, [task cards](v0/work/README.md) | Partly done (cards) |
| Team practices | Communication in issues and pull requests, knowledge sharing, onboarding, decision making and escalation, responsible AI use | `lifecycle/` | Planned (M8) |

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
- **Location:** kept in the backend repository by default, next to the behavior they describe, so code and user documentation change in the same commit. Database-held documentation is versioned there too, as seed or migration data ([database change management](#m6--shared-engineering-foundations)).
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
- [ ] Task request and plan templates that state the task type (moved to M10 with the adoption kit).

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

### M6 — Shared engineering foundations

- [ ] Security baseline mapped to OWASP ASVS chapters.
- [ ] Configuration and secrets, dependency management, error handling across boundaries.
- [ ] Database change management in the backend repository: every schema change as a versioned migration committed with the code that needs it; never editing a migration that has been applied; expand-and-contract changes so the running version keeps working; data migrations separate from schema migrations; reversible changes or a documented forward fix; migrations reviewed like code, applied by the pipeline to a disposable database first and then promoted through environments; backups before risky changes; seed and reference data versioned; schema test script updated in the same change (TEST-27, TEST-18).
- [ ] Background jobs chapter in the backend part (`backend/background-jobs.md`, rule prefix `JOB`):
  - kinds of jobs: scheduled (recurring), queued (triggered by an event or request), long-running workers and batch jobs, and when to use each;
  - every job is idempotent and safe to run again, because runs can be duplicated, retried or interrupted;
  - scheduled jobs run once per schedule even with several application instances (a lock or a single scheduler), use an explicit time zone and handle daylight-saving changes, and follow a stated policy for missed runs (skip or catch up);
  - timeouts, cancellation and graceful shutdown; checkpoints so long batches resume instead of restarting;
  - limited retries with backoff, and a visible place for jobs that keep failing;
  - concurrency limits and throttling so jobs do not overload the database or external services;
  - observability: start, end, duration, outcome and items processed for every run; alerts when a job fails **and** when it does not run at all;
  - schedules and on-off switches in configuration, an owner and a runbook for every job;
  - running jobs in the web process versus a separate worker process;
  - testing through [TEST-19](v0/testing/backend.md#test-19--test-asynchronous-processing-for-duplicates-order-and-failure).
  - Possible setting: `backend.jobs.hosting` (`in-process` or `separate-worker`).
- [ ] Caching chapter in the backend part (`backend/caching.md`, rule prefix `CACHE`):
  - cache only with a measured reason (a slow or costly read, a rate-limited dependency), never by default; record what is cached and why;
  - where to cache: HTTP caching headers and content delivery networks, an in-process cache, or a shared distributed cache, and the trade-offs of each with several instances;
  - patterns: cache-aside, read-through, write-through and write-behind, and when each fits;
  - every entry has an owner, a key scheme with a version and a tenant or user scope, and a time to live; no entry lives forever;
  - invalidation: which writes evict or update which keys, and how stale data may be for each use, agreed as a requirement;
  - never cache secrets, or personal data beyond what the privacy requirements allow; never share entries across users or tenants by mistake;
  - protecting the source: stampede prevention (single flight, early refresh, jittered expiry), negative caching, size limits and eviction policy;
  - the system still works, more slowly, when the cache is empty or unavailable; the cache is never the only copy of data;
  - observability: hit rate, latency, size and evictions, with alerts on sudden changes;
  - testing with the cache on and off, and tests for invalidation and expiry.
  - Possible setting: `backend.caching.shared` (the shared cache product category, if any).
- [ ] Logging chapter in the backend part (`backend/logging.md`, rule prefix `LOG`):
  - structured logs (key-value fields, not formatted sentences), consistent field names, levels with agreed meanings, and a correlation ID on every entry;
  - what to log: requests at boundaries, decisions and state changes that matter to operators, and each error once, where it is handled; what never to log: secrets, tokens, full card numbers, and personal data beyond what the privacy requirements allow;
  - sinks and their trade-offs: the console or standard output (for containers and platforms that collect it), **files** (rotation by size and time, retention, file permissions, disk-full behavior), **database tables** (a separate connection and table outside business transactions, size limits and cleanup, indexes for the queries operators run, never the only sink for errors), syslog or the system journal, and central platforms: OpenTelemetry collectors, Elasticsearch or OpenSearch, Grafana Loki, Seq, Splunk, Datadog and the cloud providers' log services;
  - writing asynchronously with bounded buffers, so a slow or failing sink never blocks or breaks a request, and a fallback sink for the logger's own failures;
  - retention and deletion per environment and per legal need, sampling for high-volume debug logs, and keeping audit logs (who did what) separate from diagnostic logs;
  - configuring levels and sinks per environment without code changes;
  - testing that important events are logged and that sensitive fields are masked.
  - Possible setting: `backend.logging.sinks` (list of `console`, `file`, `database`, `syslog`, `opentelemetry`, `elasticsearch`, `loki`, `seq`, `splunk`, `datadog`, `cloud`).
- [ ] Unwanted-change prevention rules and review comment taxonomy (design decision 8).
- [ ] Optional default error format based on RFC 9457 for projects without an established contract.
- [ ] Delivery lifecycle chapter: intent, plan and review artifacts, plan size threshold, verification before "done", failing test first for bug fixes, approval rules (design decisions 9 and 10).
- [ ] Refactoring and legacy modernization chapter: characterization tests, strangler fig, small reversible steps, separating refactoring from behavior changes (design decision 12).

### M7 — Delivery: branching, versioning and DevOps

- [ ] Branching chapter: the four strategies with when each fits, branch naming, short-lived branches, merge method, protected main branch, keeping branches current, and how agents create and name branches (design decision 20).
- [ ] Versioning chapter: semantic and calendar versions and build numbers, what a breaking change is for an API, a database, a library and a user interface, where the version lives, tagging releases, commit message conventions, and changelogs.
- [ ] DevOps chapter: pipeline stages and quality gates, build once and promote the same artifact, environments and configuration per environment, deployment modes and rollout strategies, rollback and roll-forward, feature flags and their removal, infrastructure as code, secrets in pipelines, and pipeline speed.
- [ ] Backend specifics: ordering database migrations with deployments (expand, deploy, contract), zero-downtime deployment, API version support periods.
- [ ] Frontend specifics: cache-busted static files, atomic switch and instant rollback, service worker updates, showing the version in the interface, mobile store releases and forced upgrades.
- [ ] Coordinating releases across separate backend and frontend repositories, and recording which versions work together.
- [ ] Settings per part, with shared defaults: `delivery.<part>.branching` (`strategy`, `namePattern`, `mergeMethod`, `maxBranchAgeDays`), `delivery.<part>.versioning` (`scheme`, `source`, `commitConvention`, `changelog`) and `delivery.<part>.deployment` (`mode`, `strategy`, `environments`, `featureFlags`).
- [ ] Task card for release.

### M8 — Lifecycle: from idea to plan

- [ ] Add a `lifecycle/` part for stages that involve no code.
- [ ] Planning and estimation: work breakdown into small deliverable steps, sizing, dependencies, risks, definition of ready and definition of done.
- [ ] Design reviews, threat modeling and privacy by design; when an architecture decision record is required.
- [ ] Manual quality assurance: exploratory testing, acceptance testing and sign-off.
- [ ] Team practices: writing issues, pull request descriptions and status updates; knowledge sharing and onboarding; decision making and escalation; responsible use of AI tools (what data may be shared, human accountability for AI output).
- [ ] Task card for estimation.

### M9 — Lifecycle: release, operations and retirement

- [ ] Release management: release notes for users, change approval and release communication (branching, versioning and deployment are in M7).
- [ ] Operations: observability (structured logs, correlation IDs, metrics, traces), service level objectives and alerting, on-call, runbooks, capacity and cost.
- [ ] Incident management: severity levels, roles, communication, blameless post-incident reviews with tracked follow-up actions.
- [ ] Evolution and retirement: technical debt register and paydown, dependency hygiene, deprecation and sunset of APIs and features, data retention and deletion, decommissioning a system.
- [ ] User documentation chapter (design decision 19): what user documentation covers, writing for users rather than developers, screenshots and examples kept current, updating it in the same change as user-visible behavior, release notes for users, and generating PDF or HTML from text sources.
- [ ] User documentation settings: `userDocumentation.formats` (`markdown`, `asciidoc`, `html`, `pdf`, `database`), `userDocumentation.repository` (`backend` default, `frontend`, `documentation`), `userDocumentation.path` (default `user-docs`), `userDocumentation.serveInApp` (default `false`) and `userDocumentation.languages`.
- [ ] Task cards for incident response, post-incident review and user documentation updates.

### M10 — Agent efficiency and adoption kit

- [ ] Generate the rule index (Markdown and JSON) from the chapters, with a CI check that it is current.
- [ ] Handbook cheatsheet: one page, printable, generated from the chapters like the rule index: each rule's ID and one-line summary grouped by part, the task types with what each may change, the settings with their defaults, the review checklist in short form, and the order of precedence. For people it is a quick reminder; for agents it is the cheapest starting point, from which they open full rules by ID only when needed.
- [ ] Adoption kit: `AGENTS.md` template that points to the settings and the rule index, with a "corrections" section for repeated mistakes; review guide template (review passes, blocking versus nit, nit cap); pull request template with the checklist; intent and plan templates; architecture decision record template.
- [ ] Task request templates for common work (feature, bug fix, refactoring, investigation), so requests to agents state scope, constraints and done criteria up front.
- [ ] Guidance on turning must-hold rules into automated gates (pre-commit checks, agent hooks, CI), since written instructions are advisory.
- [ ] Handbook evaluations: a small set of real tasks run whenever rules or templates change, to check that agents following the handbook still produce in-scope, in-style changes.
- [ ] Handbook quality checks in CI: link and anchor check, settings schema validation, Markdown lint.
- [ ] Measure the token cost of each project profile's required reading and publish it.

### M11 — Working with agents: challenge, autonomy and collaboration

- [ ] Rules for challenging decisions: when to raise a concern, the concern block format, where it is shown (conversation and pull request), the always-raised categories, and not re-raising decided points. Setting `agents.challenge` (`blocking-only`, `significant`, `all`).
- [ ] Rules for autonomy: the three action levels and the actions that always stay with people. Settings `agents.autonomy` (`advise`, `implement`, `deliver`) and `agents.approvalRequiredFor` (list of change types).
- [ ] Roles and topologies: role definitions linked to task cards, the `single`, `author-reviewer` and `lead-workers` topologies with when each pays off, and handoff artifacts. Settings `agents.topology` and `agents.maxParallel`.
- [ ] Human interaction: default checkpoints, ask-or-assume rule, the standard handoff report. Setting `agents.checkpoints`.
- [ ] Guidance for mapping these settings onto agent tool permissions, branch protection and pipeline gates.
- [ ] Export the task cards and roles as agent skills in common tool formats, generated from the handbook rather than written by hand.
- [ ] Settings inheritance (`extends` a shared settings file; objects merge, lists replace) and per-folder settings for repositories with several codebases (nearest file wins).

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
