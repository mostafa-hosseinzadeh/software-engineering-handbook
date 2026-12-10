# 7. Documentation

Documentation is a maintained software deliverable, reviewed and updated throughout the lifecycle.

## DOC-01 — Keep project documentation in its own repository

Store a project's documentation in a separate Git repository named after the main source repository with a `docs` suffix, for example `inventory` → `inventorydocs`. Components of one project share its documentation repository; each independently versioned project has its own. Do not add project documentation to the source repository. Executable artifacts such as schema test scripts ([DATA-06](05-data-and-persistence.md#data-06--maintain-a-complete-read-only-schema-test-script)) stay in the source repository; their guides go in the documentation repository.

Before writing, check the derived path and its Git root. Reuse an existing documentation repository and its organization. If none exists, create and initialize it locally as part of the documentation task, without creating or pushing to a remote unless asked. Report a conflicting path instead of overwriting it, and never fall back to writing into the source repository.

Shared standards, such as this handbook, stay in their own repository.

## DOC-02 — Synchronize documentation with significant changes

Review and update the affected documentation in the same delivery as each significant change:

| Change | Documentation to review |
| --- | --- |
| Route, method, request/response, validation, authentication or errors | Endpoint reference, examples, integrations, troubleshooting |
| Business workflow, eligibility, calculation, state transition or retry behavior | Use cases, business rules, lifecycle and sequence diagrams, test scenarios, recovery procedures |
| Configuration key, default, precedence, environment or feature flag | Configuration inventory, setup, deployment and operations guides |
| Table, column, relationship, constraint, index, migration or transaction behavior | Data model, diagrams, SQL examples, migration and recovery guides |

Keep synchronization scoped to the change. If no update is needed, record which documents were reviewed and why. If the documentation repository or the evidence is unavailable, record the gap and leave the work item open. The handoff names both repositories and their revisions; they are separate commits.

## DOC-03 — Run a comprehensive review as a resumable task

A full documentation review is a separate task per project, bound to one source repository and one documentation repository. Keep a durable progress record in the documentation repository (an existing one, or `reference/documentation-review-progress.md`) containing:

- project, source checkout, branch and reviewed commit, plus relevant uncommitted changes;
- documentation checkout, branch and starting revision;
- scope, language and applicable instructions;
- discovery inventory, gaps, completed and remaining sections;
- source references for important claims and the revision last checked;
- verification performed, results, unavailable dependencies and open questions;
- the next concrete action.

Update the record after each coherent section. On resumption, compare the recorded revision with the current checkout and recheck affected sections. Do not call a partial review complete.

Cover the areas the project actually has: architecture, use cases, business rules and lifecycles, data model, APIs, integrations, background jobs, configuration, observability, troubleshooting, development, tests, deployment and security. Mark an area not applicable with a reason rather than creating empty sections. Finish with a coverage report (an existing one, or `reference/documentation-coverage.md`): coverage matrix, changes, findings, verification results, limitations and follow-up work.

## DOC-04 — Document what is true and how you know it

- Describe behavior from current source and verified configuration or schema, not from memory or plans.
- Distinguish current behavior, approved decisions, configuration-dependent behavior, proposals and unverified information. Record the source, version or decision date for important claims.
- An API existing does not prove a UI exposes it; a code default does not prove the deployed value.
- Never invent contracts, decisions, translations or test coverage. Report deviations from team rules as findings; a documentation task does not authorize fixing application behavior.
- Documentation-only work keeps the source checkout read-only and never runs destructive commands or exposes secrets.
- Verify descriptions, examples, diagrams, links and the documentation index.

## DOC-05 — Write for the reader's task

Lead with the main behavior or result, then the actor or trigger, checks, conditions, timing, outcome and exceptions. Use numbered steps for ordered actions, bullets for parallel items, tables for definitions and comparisons, and decision tables for conditions and outcomes. Give empty table cells an explicit meaning such as "not applicable" or "not yet decided". Keep reference numbers for rules, scenarios and acceptance criteria stable across versions.

Examples state the activity, quantity, unit, time and outcome, agree with the actual rule and are labeled as illustrative. Include boundary times, incomplete cases and repeated requests where relevant. Use Mermaid for diagrams, keep its source next to any exported image, and check labels and arrows against the prose.

Adapt depth to the audience: product readers need rules and acceptance criteria; operators need access, settings, steps and checks; support needs case data, tools and escalation; engineers need contracts, retry behavior and recovery. Maintain a glossary of domain terms and use them consistently.

## DOC-06 — Language

Use the language the project requested or already uses; default to English. For Persian documentation, also apply [Persian documentation](07a-persian-documentation.md). Preserve technical identifiers and product meaning in every language.
